(() => {
  const root = document.documentElement;
  const key = 'leedl-tw-completed';
  const getDone = () => new Set(JSON.parse(localStorage.getItem(key) || '[]'));
  const saveDone = (set) => localStorage.setItem(key, JSON.stringify([...set]));

  const savedTheme = localStorage.getItem('leedl-tw-theme');
  if (savedTheme === 'dark') root.dataset.theme = 'dark';
  document.querySelectorAll('[data-theme]').forEach((button) => {
    button.addEventListener('click', () => {
      root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
      localStorage.setItem('leedl-tw-theme', root.dataset.theme);
    });
  });

  let fontStep = Number(localStorage.getItem('leedl-tw-font') || 0);
  const applyFont = () => root.style.setProperty('--reader-scale', String(1 + fontStep * 0.08));
  applyFont();
  document.querySelectorAll('[data-font]').forEach((button) => {
    button.addEventListener('click', () => {
      fontStep = (fontStep + 1) % 4;
      localStorage.setItem('leedl-tw-font', String(fontStep));
      applyFont();
    });
  });

  const updateStates = () => {
    const done = getDone();
    document.querySelectorAll('[data-card-state]').forEach((node) => {
      const complete = done.has(node.dataset.cardState);
      node.textContent = complete ? '已完成' : '尚未完成';
      node.closest('.chapter-card')?.classList.toggle('is-complete', complete);
    });
    document.querySelectorAll('[data-complete-state]').forEach((node) => {
      node.textContent = done.has(node.dataset.completeState) ? '本章已完成' : '完成後可在本機保存進度';
    });
    document.querySelectorAll('[data-complete]').forEach((button) => {
      button.textContent = done.has(button.dataset.complete) ? '取消完成標記' : '標記本章完成';
    });
  };
  document.querySelectorAll('[data-complete]').forEach((button) => {
    button.addEventListener('click', () => {
      const done = getDone();
      const slug = button.dataset.complete;
      done.has(slug) ? done.delete(slug) : done.add(slug);
      saveDone(done);
      updateStates();
    });
  });
  updateStates();

  const search = document.querySelector('#course-search');
  const cards = [...document.querySelectorAll('.chapter-card')];
  const count = document.querySelector('#search-count');
  if (search) {
    const filter = () => {
      const query = search.value.trim().toLocaleLowerCase('zh-Hant-TW');
      let visible = 0;
      cards.forEach((card) => {
        const match = !query || card.dataset.search.includes(query);
        card.hidden = !match;
        if (match) visible += 1;
      });
      if (count) count.textContent = query ? `找到 ${visible} 個章節` : '';
    };
    search.addEventListener('input', filter);
  }
})();
