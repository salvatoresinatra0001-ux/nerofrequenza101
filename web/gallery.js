(() => {
  const links = [...document.querySelectorAll('.openpic')]
  const visible = () => links.filter(link => !link.closest('[hidden]'))
  const buttons = document.querySelectorAll('[data-pick]')
  buttons.forEach(button => button.addEventListener('click', () => {
    const filter = button.dataset.pick
    buttons.forEach(item => item.setAttribute('aria-pressed', String(item === button)))
    for (const link of links) {
      const frame = link.closest('.frame')
      frame.hidden = filter !== 'all' && !frame.dataset.sub.includes(filter)
    }
    for (const era of document.querySelectorAll('.era')) {
      era.hidden = !era.querySelector('.frame:not([hidden])')
    }
    document.querySelector('.pick output').textContent = visible().length + ' foto'
  }))
  const modal = document.createElement('dialog')
  modal.className = 'viewer'
  modal.setAttribute('aria-label', 'Visualizzatore fotografico')
  modal.innerHTML = `<div class="tools"><button type="button" aria-label="Foto precedente">Indietro</button>
    <output aria-live="polite"></output><button type="button" aria-label="Foto successiva">Avanti</button>
    <button type="button" autofocus>Chiudi ×</button></div><img alt=""><div class="legend"></div>`
  document.body.append(modal)
  const [prev,next,exit] = modal.querySelectorAll('button')
  const image = modal.querySelector('img')
  let current
  function show(link) {
    current = link
    const list = visible()
    const label = link.nextElementSibling.cloneNode(true)
    image.alt = link.querySelector('img').alt
    image.src = link.href
    modal.querySelector('.legend').replaceChildren(...label.childNodes)
    modal.querySelector('output').textContent = (list.indexOf(link)+1) + ' / ' + list.length
    prev.disabled = next.disabled = list.length < 2
    if (!modal.open) modal.showModal()
  }
  function move(delta) {
    const list = visible()
    show(list[(list.indexOf(current)+delta+list.length)%list.length])
  }
  links.forEach(link => link.addEventListener('click', event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return
    event.preventDefault()
    show(link)
  }))
  prev.onclick = () => move(-1)
  next.onclick = () => move(1)
  exit.onclick = () => modal.close()
  modal.addEventListener('keydown', event => {
    if (event.key === 'ArrowLeft') move(-1)
    if (event.key === 'ArrowRight') move(1)
  })
  let start
  image.addEventListener('touchstart', event => {
    start = event.touches.length === 1 ? event.touches[0].clientX : null
  }, {passive:true})
  image.addEventListener('touchend', event => {
    if (start == null) return
    const dx = event.changedTouches[0].clientX-start
    if (Math.abs(dx)>65) move(dx<0 ? 1 : -1)
    start = null
  })
})()
