// Presets are relative to the original image, in percentages. Keep the article intact.
(() => {
  const script = document.getElementById('ey-image-fields');
  if (!script || typeof HTMLDialogElement === 'undefined') return;
  const {ui, images} = JSON.parse(script.dataset.areas);
  function contextFor(img, label) {
    // Use a nearby sentence only when it explicitly mentions this control.
    const normalize = text => text.replace(/\s+/g, ' ').trim();
    const key = label.toLocaleLowerCase();
    if (key.length < 3) return '';
    for (const dir of ['previousElementSibling', 'nextElementSibling']) {
      let el = img[dir];
      for (let i=0; i<3 && el && el.matches('p,ul,ol'); i++,el=el[dir]) {
        const text = normalize(el.textContent);
        const sentence = (text.match(/[^.!?]+[.!?]+|[^.!?]+$/g) || []).map(s => s.trim()).find(t =>
          t.length > key.length+10 && t.length <= 165 && (' '+t.toLocaleLowerCase().replace(/[.,:;!?«»„“”()]/g, ' ')+' ').includes(' '+key+' '));
        if (sentence) return sentence;
      }
    }
    return '';
  }
  const make=(tag,cls,label='')=>{
    const e=document.createElement(tag); e.className=cls; e.textContent=label;
    if(tag==='button')e.type='button';
    return e;
  };
  const icon=n=>{const el=make('i','fa fa-'+n);el.setAttribute('aria-hidden','true');return el;};
  const dialog=make('dialog','em-zoom');
  const back=make('button','em-back',ui.close);
  back.prepend(icon('times'));
  const zoomtitle=make('strong','em-name');
  const head=make('div','em-head');
  const canvas=make('div','em-canvas');
  const large=make('img','em-large');
  const scale=make('button','em-scale');
  const view=make('div','em-view');
  const enlargedBox=make('span','em-box');
  enlargedBox.setAttribute('aria-hidden','true');
  head.append(zoomtitle,scale,back);
  view.append(large,enlargedBox);
  canvas.append(view);
  dialog.append(head,canvas);
  document.body.append(dialog);
  function highlight(box,area) {
    box.hidden=!area;
    if(area){
      const [left,top,width,height]=area.map(a=>a+'%');
      Object.assign(box.style,{left,top,width,height});
    }
  }
  back.onclick=()=>dialog.close();
  dialog.onclick=e=>{if(e.target===dialog)dialog.close();};
  let active;
  function size(real,fitSelection=false){
    large.style.removeProperty('width');
    large.style.removeProperty('height');
    canvas.classList.toggle('em-actual',real);
    scale.textContent=real?ui.whole:ui.size;
    if(real)requestAnimationFrame(()=>{
      const [x,y,w,h]=active||[0,0,100,100];
      if(fitSelection && active){
        // Fit the field first, then allow full resolution on demand.
        const factor=Math.min(1,
          Math.max(1,canvas.clientWidth-24)*100/(large.clientWidth*w),
          Math.max(1,canvas.clientHeight-24)*100/(large.clientHeight*h));
        if(factor<1){
          large.style.width=Math.floor(large.clientWidth*factor)+'px';
          large.style.height='auto';
        }
      }
      canvas.scrollLeft=large.clientWidth*(x+w/2)/100-canvas.clientWidth/2;
      canvas.scrollTop=large.clientHeight*(y+h/2)/100-canvas.clientHeight/2;
    });
  }
  large.onclick=scale.onclick=()=>size(!canvas.classList.contains('em-actual'));

  document.querySelectorAll('article#o_content img').forEach(img => {
    const file = decodeURIComponent(new URL(img.src).pathname.split('/').pop());
    const record = images[file];
    if (!record || img.closest('a, .em-example')) return;
    const [width,height,items,title,id,selected] = record;
    if (img.naturalWidth && (img.naturalWidth !== width || img.naturalHeight !== height)) return;
    const heading = img.closest('section')?.querySelector('h1,h2,h3,h4,h5,h6');
    const label = title || img.alt || heading?.textContent.replace(/[¶#]\s*$/, '').trim() || ui.shot;
    const fields = items.map(([name,x,y,w,h,tip]) =>
      [name,[x,y,w,h],tip || contextFor(img,name) || label+' · '+name]);
    const fig=make('figure','em-example');
    if(id && !document.getElementById(id)) fig.id=id;
    if (!img.hasAttribute('width') && !img.hasAttribute('height')) {
      img.width=width;
      img.height=height;
    }
    const tools=make('div','em-tools');
    const group=make('div','em-choices');
    group.setAttribute('role','group');group.setAttribute('aria-label',label+' – '+ui.focus);
    const zoom=make('button','em-open');zoom.append(icon('expand'),make('span','',ui.zoom));zoom.setAttribute('aria-label',ui.zoom+' – '+label);
    const frame=make('button','em-frame');frame.setAttribute('aria-label',ui.zoom+' – '+label);
    const box=make('span','em-box');box.setAttribute('aria-hidden','true');
    const caption=make('figcaption','em-foot');
    const note=make('span','em-note');note.setAttribute('aria-live','polite');
    caption.append(icon('info-circle'),note);
    if(!img.alt) img.alt=label;
    img.classList.add('o-no-modal');
    img.before(fig);
    frame.append(img,box);
    tools.append(group,zoom);
    fig.append(tools,frame,caption);
    const entries=[[ui.whole,null,label],...fields];
    let on=0;
    function set(n){
      on=n;const [name,area,hint]=entries[n];
      [...group.children].forEach((b,j)=>b.setAttribute('aria-pressed',String(n===j)));
      highlight(box,area);
      note.textContent=hint;
      caption.classList.toggle('em-active',!!n);
    }
    entries.forEach(([text],j)=>{
      const b=make('button','em-choice',text);
      if(!j)b.prepend(icon('image'));
      b.onclick=()=>set(j);
      b.onkeydown=e=>{
        if(!['ArrowLeft','ArrowRight'].includes(e.key))return;
        e.preventDefault();const n=(j+entries.length+(e.key==='ArrowRight'?1:-1))%entries.length;
        group.children[n].focus({preventScroll:true});set(n);
      };
      group.append(b);
    });
    frame.onclick=zoom.onclick=()=>{
      large.width=width;large.height=height;large.src=img.src;large.alt=label;active=entries[on][1];
      highlight(enlargedBox,active);
      zoomtitle.textContent=on?entries[on][0]:label;
      dialog.setAttribute('aria-label',label);
      dialog.showModal();
      size(!!on && (innerWidth<700 || active[2]<30),true);
      back.focus({preventScroll:true});
    };
    set(selected?1:0);
    // A replacement screenshot with different dimensions needs new coordinates.
    img.addEventListener('load', () => {
      if (img.naturalWidth !== width || img.naturalHeight !== height) {
        set(0);
        group.hidden=true;
      }
    }, {once:true});
  });
})();
