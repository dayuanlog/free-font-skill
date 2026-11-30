/* Lightweight chooser. Preview images do not load or embed font binaries. */
(() => {
  'use strict';
  const data = window.FONT_CATALOG;
  const $ = id => document.getElementById(id);
  if (!data || !Array.isArray(data.fonts)) { $('load-error').hidden = false; return; }
  const fonts = data.fonts.filter(font => font.status === 'indexed' && font.preview);
  const byId = new Map(fonts.map(font => [font.id, font]));
  const byVariant = new Map(fonts.flatMap(font => font.variants.map(variant => [variant.id, {font,variant}])));
  const current = new Map(fonts.map(font => [font.id,font.default_variant]));
  const selected = new Set();
  const options = font => font.variants.map(v => `<option value="${escape(v.id)}" ${current.get(font.id)===v.id?'selected':''}>${escape(v.style)} · ${v.weight}</option>`).join('');
  let category = '全部', query = '', activeDetail = null, toastTimer;
  const escape = value => String(value ?? '').replace(/[&<>"']/g, char => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[char]));
  const shortVersion = font => (font.version.match(/(?:Version\s*|Ver\s*)?(\d+(?:\.\d+)+)/i) || [,''])[1];
  const style = font => (font.style || '').split(' · ')[0] || String(font.weight);
  const licenseName = font => ({'OFL-1.1':'SIL OFL 1.1','EPL-1.0':'EPL 1.0','author-declaration':'作者商用声明'}[font.license.type] || font.license.type);
  function readHash() {
    selected.clear();
    const ids = new URLSearchParams(location.hash.slice(1)).get('fonts') || '';
    ids.split(',').forEach(id => { if (byVariant.has(id)) {selected.add(id);current.set(byVariant.get(id).font.id,id);} else if(byId.has(id)){selected.add(byId.get(id).default_variant);} });
  }
  function writeHash() {
    const hash = selected.size ? '#fonts=' + encodeURIComponent([...selected].join(',')) : '';
    try { history.replaceState(null, '', location.pathname + location.search + hash); }
    catch (_) { if (location.hash !== hash) location.hash = hash; }
  }
  function getSelection() {
    return {schema_version:1, fonts:[...selected].map(id => {
      const {font,variant} = byVariant.get(id);
      return {id:variant.id,family_id:font.id,name:font.name,filename:variant.filename,weight:variant.weight,version:variant.version,document:font.document,acquisition:font.download.kind};
    })};
  }
  function getPrompt() {
    if (!selected.size) return '';
    return '请使用 free-font-skill，把以下字体用于当前创作：\n\n' + [...selected].map((id,index) => {
      const {font,variant} = byVariant.get(id);
      return `${index+1}. ${font.name}\n   字体 ID：${variant.id}\n   文件：${variant.filename}\n   字重：${variant.weight}\n   说明：${font.document}\n   获取：python scripts/fetch_font.py ${variant.id} --json`;
    }).join('\n\n') + '\n\n先读取所选字体说明，复用缓存或按登记方式获取文件，再把脚本返回的实际路径接入当前项目。';
  }
  function toast(message) {
    $('toast').textContent = message; $('toast').hidden = false;
    clearTimeout(toastTimer); toastTimer = setTimeout(() => { $('toast').hidden = true; }, 2800);
  }
  function syncSelection(updateUrl=true) {
    if (updateUrl) writeHash();
    $('selection-bar').hidden = !selected.size;
    $('selection-count').textContent = selected.size;
    $('selection-chips').innerHTML = [...selected].map(id => `<span class="selection-chip">${escape(byVariant.get(id).font.name + ' ' + byVariant.get(id).variant.weight)}</span>`).join('');
    document.querySelectorAll('.font-card').forEach(card => {
      const family = byId.get(card.dataset.fontId);
      const chosen = selected.has(current.get(family.id));
      card.classList.toggle('is-selected', family.variants.some(v => selected.has(v.id)));
      const selector = card.querySelector('[data-weight]');
      if(selector) selector.value = current.get(family.id);
      const button = card.querySelector('.card-select');
      button.setAttribute('aria-pressed', String(chosen)); button.textContent = chosen ? '✓' : '+';
      button.setAttribute('aria-label', (chosen ? '取消选择 ' : '选择 ') + byId.get(card.dataset.fontId).name);
    });
    $('selection-data').textContent = JSON.stringify(getSelection());
    document.body.dataset.selectedFontIds = [...selected].join(',');
    if (activeDetail) $('select-detail').textContent = selected.has(current.get(activeDetail)) ? '移出已选' : '选择字体';
    document.dispatchEvent(new CustomEvent('fontselectionchange',{detail:getSelection()}));
  }
  function toggle(id) { selected.has(id) ? selected.delete(id) : selected.add(id); syncSelection(); }
  function render() {
    const result = fonts.filter(font => (category === '全部' || font.categories.includes(category)) && [font.name,font.id,font.filename,font.family,font.category,font.uses,...font.variants.map(v=>v.filename+' '+v.style+' '+v.weight),...font.tags].join(' ').toLocaleLowerCase().includes(query.toLocaleLowerCase()));
    $('result-count').textContent = result.length + ' 款字体';
    $('empty-state').hidden = result.length !== 0;
    $('font-grid').innerHTML = result.map(font => `<article class="font-card" data-font-id="${escape(font.id)}"><button class="card-preview" data-detail="${escape(font.id)}" aria-label="查看 ${escape(font.name)} 的预览与说明"><img src="${escape(font.preview)}" alt="${escape(font.name)} 真实字形预览" width="960" height="600" loading="lazy" decoding="async"><span class="preview-zoom" aria-hidden="true">↗</span></button><div class="card-body"><div class="card-heading"><div><h3>${escape(font.name)}</h3><p class="card-version">预览 ${escape(style(font))} / ${escape(font.weight)} <span aria-hidden="true">·</span> v${escape(shortVersion(font))}</p></div><button class="card-select" data-select="${escape(font.id)}" aria-pressed="false" aria-label="选择 ${escape(font.name)}">+</button></div>${font.variants.length>1?`<label class="weight-picker">使用字重<select data-weight="${escape(font.id)}" aria-label="${escape(font.name)} 使用字重">${options(font)}</select></label>`:''}<div class="card-tags"><span class="tag category">${escape(font.categories[0])}</span>${font.tags.slice(0,2).map(tag => `<span class="tag">${escape(tag)}</span>`).join('')}</div><p class="card-use">${escape(font.uses)}</p></div></article>`).join('');
    $('category-filters').querySelectorAll('button').forEach(button => button.setAttribute('aria-pressed',String(button.dataset.category === category)));
    syncSelection(false);
  }
  function showDetail(id) {
    const font = byId.get(id); if (!font) return;
    activeDetail = id;
    $('detail-title').textContent = font.name;
    $('detail-image').src = font.preview; $('detail-image').alt = font.name + ' 深浅组合预览';
    $('detail-description').textContent = font.category + ' · ' + font.tags.join('、') + '。适合：' + font.uses;
    const variant = byVariant.get(current.get(id)).variant;
    $('detail-weight').innerHTML = options(font);
    $('detail-weight-row').hidden = font.variants.length<2;
    const pairs = [['预览字重',`${style(font)} / ${font.weight}`],['所选文件',variant.filename],['使用字重',`${variant.style} / ${variant.weight}`],['版本',variant.version],['字体 ID',variant.id]];
    $('detail-metadata').innerHTML = pairs.map(([key,value]) => `<dt>${escape(key)}</dt><dd>${escape(value)}</dd>`).join('');
    $('detail-reading').textContent = font.reading;
    $('detail-license-title').textContent = licenseName(font);
    $('detail-license-summary').textContent = font.license.summary;
    $('detail-permissions').innerHTML = font.license.permissions.slice(0,5).map(item => `<dt>${escape(item.action)}</dt><dd>${escape(item.scope)}</dd>`).join('');
    $('detail-document').href = font.document;
    $('detail-source').href = font.homepage || font.document;
    $('select-detail').textContent = selected.has(current.get(id)) ? '移出已选' : '选择字体';
    $('font-dialog').showModal();
  }
  $('total-fonts').textContent = fonts.length;
  $('total-files').textContent = fonts.reduce((sum,font)=>sum+font.variants.length,0);
  const pending = data.fonts.filter(font => font.status === 'pending');
  $('pending-note').textContent = pending.length ? '另有 ' + pending.length + ' 个资料条目等待文件：' + pending.map(font => font.name).join('、') + '。' : '';
  $('category-filters').innerHTML = ['全部','黑体','宋体','手写','书法','标题','圆体','英文'].map(label => `<button class="filter" data-category="${label}" aria-pressed="${label==='全部'}">${label}</button>`).join('');
  $('category-filters').addEventListener('click',event => { const button=event.target.closest('[data-category]');if(button){category=button.dataset.category;render();} });
  $('font-search').addEventListener('input',event => { query=event.target.value.trim();render(); });
  $('reset-filters').addEventListener('click',() => { category='全部';query='';$('font-search').value='';render(); });
  $('font-grid').addEventListener('click',event => { const select=event.target.closest('[data-select]');if(select){toggle(current.get(select.dataset.select));return;}const detail=event.target.closest('[data-detail]');if(detail)showDetail(detail.dataset.detail); });
  $('font-grid').addEventListener('change',event => {if(event.target.matches('[data-weight]')){current.set(event.target.dataset.weight,event.target.value);syncSelection(false);}});
  $('detail-weight').addEventListener('change',event => {if(activeDetail){current.set(activeDetail,event.target.value);const font=byId.get(activeDetail);const v=byVariant.get(event.target.value).variant;$('detail-metadata').innerHTML=[['预览字重',`${style(font)} / ${font.weight}`],['所选文件',v.filename],['使用字重',`${v.style} / ${v.weight}`],['版本',v.version],['字体 ID',v.id]].map(([k,value])=>`<dt>${escape(k)}</dt><dd>${escape(value)}</dd>`).join('');syncSelection(false);}});
  $('select-detail').addEventListener('click',() => { if(activeDetail)toggle(current.get(activeDetail)); });
  $('close-detail').addEventListener('click',() => $('font-dialog').close());
  $('font-dialog').addEventListener('click',event => { if(event.target===$('font-dialog')){const rect=event.target.getBoundingClientRect();if(event.clientX<rect.left||event.clientX>rect.right||event.clientY<rect.top||event.clientY>rect.bottom)event.target.close();} });
  $('clear-selection').addEventListener('click',() => {selected.clear();syncSelection();});
  $('copy-selection').addEventListener('click',async () => {
    if(!selected.size)return;
    try { if(!navigator.clipboard?.writeText)throw new Error('clipboard unavailable');await navigator.clipboard.writeText(getPrompt());toast('已复制，回到创作对话粘贴即可。'); }
    catch(_){$('copy-text').value=getPrompt();$('copy-dialog').showModal();$('copy-text').focus();$('copy-text').select();}
  });
  $('close-copy').addEventListener('click',() => $('copy-dialog').close());
  $('export-selection').addEventListener('click',() => {
    const blob=new Blob([JSON.stringify(getSelection(),null,2)],{type:'application/json;charset=utf-8'});const url=URL.createObjectURL(blob);const anchor=document.createElement('a');anchor.href=url;anchor.download='font-selection.json';anchor.click();setTimeout(()=>URL.revokeObjectURL(url),1000);toast('已导出 font-selection.json');
  });
  addEventListener('hashchange',() => {readHash();syncSelection(false);});
  window.freeFontPreview=Object.freeze({getSelection,getPrompt,clearSelection(){selected.clear();syncSelection();}});
  readHash();render();
})();
