// 无脚本或浏览器禁用剪贴板时，保留每题的永久链接和泰文出处。
if (navigator.clipboard && navigator.clipboard.writeText) {
  for (const section of document.querySelectorAll('.boi-answer')) {
    const button = section.querySelector('button');
    const status = section.querySelector('[role="status"]');
    const trad = document.documentElement.lang === 'zh-Hant';
    const source = section.querySelector('.original');
    const url = document.querySelector('link[rel="canonical"]').href + '#' + section.id;
    button.hidden = false;
    button.addEventListener('click', async () => {
      const text = [section.querySelector('h2').textContent, section.querySelector('p').textContent,
        document.title + ' ' + url, source.textContent.replace('↗', '') + ' ' + source.href].join('\n');
      try {
        await navigator.clipboard.writeText(text);
        status.textContent = trad ? '已複製答案和出處' : '已复制答案和出处';
      } catch {
        status.textContent = trad ? '請手動複製本題連結' : '请手动复制本题链接';
      }
    });
  }
}
