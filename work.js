document.querySelectorAll('.demo').forEach(demo=>{
 const buttons=demo.querySelectorAll('button')
 const frames=demo.querySelectorAll('.frame')
 buttons.forEach((button,index)=>button.addEventListener('click',()=>{
  buttons.forEach((item,i)=>{
   item.setAttribute('aria-pressed',i===index)
   frames[i].classList.toggle('active',i===index)
  })
  demo.querySelector('p').textContent=button.dataset.note
 }))
})
