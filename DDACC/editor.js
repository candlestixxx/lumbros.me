/* ==========================================================================
   DDACC Proposal Viewer & Lightweight In-Browser Editor
   ========================================================================== */
(function () {
  const pages = Array.from(document.querySelectorAll('.page'));
  const totalPages = pages.length;
  let currentPage = 1;
  let singleMode = false;
  let editMode = false;

  const pageSelect = document.getElementById('pageSelect');
  const prevBtn = document.getElementById('prevPageBtn');
  const nextBtn = document.getElementById('nextPageBtn');
  const pageIndicator = document.getElementById('pageIndicator');
  const modeToggleBtn = document.getElementById('modeToggleBtn');
  const editToggleBtn = document.getElementById('editToggleBtn');
  const downloadHtmlBtn = document.getElementById('downloadHtmlBtn');
  const resetEditsBtn = document.getElementById('resetEditsBtn');
  const printBtn = document.getElementById('printBtn');

  // Snapshot original innerHTML of each page so Reset works cleanly
  const originalPages = pages.map((p) => p.innerHTML);

  function setCurrentPage(num, shouldScroll) {
    const clamped = Math.max(1, Math.min(totalPages, num));
    currentPage = clamped;

    pages.forEach((p, idx) => {
      p.classList.toggle('is-current', idx + 1 === currentPage);
    });

    if (pageSelect) pageSelect.value = String(currentPage);
    if (pageIndicator) pageIndicator.textContent = `Page ${currentPage} / ${totalPages}`;
    if (prevBtn) prevBtn.disabled = currentPage <= 1;
    if (nextBtn) nextBtn.disabled = currentPage >= totalPages;

    if (shouldScroll) {
      if (singleMode) {
        window.scrollTo({ top: 0, behavior: 'smooth' });
      } else {
        const target = pages[currentPage - 1];
        if (target) target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    }

    if (history.replaceState) {
      history.replaceState(null, '', `#page-${currentPage}`);
    }
  }

  function setSingleMode(enabled) {
    singleMode = enabled;
    document.body.classList.toggle('single-page-mode', singleMode);
    if (modeToggleBtn) {
      modeToggleBtn.textContent = singleMode ? 'All 16 Pages' : 'Single Page';
      modeToggleBtn.classList.toggle('active', singleMode);
    }
    setCurrentPage(currentPage, true);
  }

  function setEditMode(enabled) {
    editMode = enabled;
    document.body.classList.toggle('editing', editMode);
    pages.forEach((p) => {
      const body = p.querySelector('.page-body');
      if (body) {
        body.contentEditable = editMode ? 'true' : 'false';
        body.spellcheck = editMode;
      }
    });
    if (editToggleBtn) {
      editToggleBtn.textContent = editMode ? 'Done Editing' : 'Edit Text';
      editToggleBtn.classList.toggle('edit-active', editMode);
    }
  }

  function downloadUpdatedHtml() {
    // Temporarily disable editing attributes so exported HTML is clean
    const wasEditing = editMode;
    if (wasEditing) setEditMode(false);
    const wasSingle = singleMode;
    if (wasSingle) document.body.classList.remove('single-page-mode');

    const htmlDoc = '<!DOCTYPE html>\n' + document.documentElement.outerHTML;
    const blob = new Blob([htmlDoc], { type: 'text/html;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'index.html';
    document.body.appendChild(a);
    a.click();
    a.remove();
    URL.revokeObjectURL(url);

    if (wasSingle) document.body.classList.add('single-page-mode');
    if (wasEditing) setEditMode(true);
  }

  // Event listeners
  if (pageSelect) {
    pageSelect.addEventListener('change', () => {
      setCurrentPage(Number(pageSelect.value), true);
    });
  }

  if (prevBtn) {
    prevBtn.addEventListener('click', () => setCurrentPage(currentPage - 1, true));
  }

  if (nextBtn) {
    nextBtn.addEventListener('click', () => setCurrentPage(currentPage + 1, true));
  }

  if (modeToggleBtn) {
    modeToggleBtn.addEventListener('click', () => setSingleMode(!singleMode));
  }

  if (editToggleBtn) {
    editToggleBtn.addEventListener('click', () => setEditMode(!editMode));
  }

  if (downloadHtmlBtn) {
    downloadHtmlBtn.addEventListener('click', downloadUpdatedHtml);
  }

  if (resetEditsBtn) {
    resetEditsBtn.addEventListener('click', () => {
      if (!confirm('Reset all unsaved text edits back to the original proposal?')) return;
      pages.forEach((p, idx) => {
        p.innerHTML = originalPages[idx];
      });
      if (editMode) setEditMode(true);
    });
  }

  if (printBtn) {
    printBtn.addEventListener('click', () => {
      const wasEditing = editMode;
      if (wasEditing) setEditMode(false);
      window.print();
      if (wasEditing) setEditMode(true);
    });
  }

  // Keyboard navigation in Single Page mode (when not editing)
  document.addEventListener('keydown', (e) => {
    if (editMode || !singleMode) return;
    if (e.target && ['INPUT', 'SELECT', 'TEXTAREA'].includes(e.target.tagName)) return;
    if (e.key === 'ArrowRight' || e.key === 'PageDown') {
      e.preventDefault();
      setCurrentPage(currentPage + 1, true);
    } else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {
      e.preventDefault();
      setCurrentPage(currentPage - 1, true);
    }
  });

  // Track visible page while scrolling in All Pages mode
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(
      (entries) => {
        if (singleMode) return;
        let best = null;
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            if (!best || entry.intersectionRatio > best.intersectionRatio) {
              best = entry;
            }
          }
        });
        if (best) {
          const pno = Number(best.target.dataset.page);
          if (pno && pno !== currentPage) {
            currentPage = pno;
            if (pageSelect) pageSelect.value = String(currentPage);
            if (pageIndicator) pageIndicator.textContent = `Page ${currentPage} / ${totalPages}`;
            if (prevBtn) prevBtn.disabled = currentPage <= 1;
            if (nextBtn) nextBtn.disabled = currentPage >= totalPages;
          }
        }
      },
      { threshold: [0.35, 0.6] }
    );
    pages.forEach((p) => observer.observe(p));
  }

  // Honor hash like #page-6 on initial load
  const hashMatch = window.location.hash.match(/^#page-(\d+)$/);
  if (hashMatch) {
    setCurrentPage(Number(hashMatch[1]), true);
  } else {
    setCurrentPage(1, false);
  }
})();
