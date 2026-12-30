const c=document.querySelector('canvas').getContext('2d',{willReadFrequently:true}),toggles=[...document.querySelectorAll('input')]
c.scale(2,2)
function draw(){
const [lidar,boxes,free]=toggles.map(t=>t.checked)
let seed=52
const rand=()=> (seed=seed*16807%2147483647)/2147483647
const P=(x,y,z)=>[358+x*525/z,164+(2.9-y)*525/z]
const blue='#185abd',dark='#123772',mint='#109e91',orange='#eb6525'
function point(x,y,z,color,size=1.3){
 let [a,b]=P(x,y,z)
 if(a<0||a>720||b<0||b>440)return
 c.fillStyle=color;c.fillRect(a,b,size,size)
}
function path(points,color,width=1,fill=false){
 c.beginPath();points.forEach(p=>c.lineTo(...P(...p)))
 c.lineWidth=width;c.strokeStyle=c.fillStyle=color
 if(fill)c.fill();else c.stroke()
}
c.clearRect(0,0,720,440)
if(free){
 path([[-1.68,0,5.5],[1.68,0,5.5],[1.68,0,23],[-1.68,0,23]],'#c3f2e8',1,true)
 for(let x of [-1.68,1.68])path([[x,0,5.5],[x,0,23]],mint,1.4)
 for(let i=0;i<2900;i++)point(3.3*(rand()-.5),0,6+rand()**2*17,'#38baa980')
}
if(lidar){
 for(let i=0;i<18500;i++){
 let z=5.7+rand()**2*65,x=(rand()-.5)*17
 c.globalAlpha=.22+rand()*.45
 point(x,rand()*.035,z,Math.abs(x)<1.68&&free?mint:blue,1.4)
 }
 for(let s of [-1,1]){
 for(let z=7;z<90;z+=.035){
 for(let x of [5.3,5.42,6.7])point(s*x,rand()*.1,z,dark,1.7)
 if(z%5<2.9)for(let j=0;j<4;j++)point(s*(1.8+rand()*.11),0,z,blue,1.6)
 }
 for(let z=13;z<85;z+=9){
 let h=5+rand()*10
 for(let i=0;i<4900;i++){
 let y=rand()*h,a=rand()*8
 c.globalAlpha=.13+rand()*.5
 point(s*(8+rand()*.07),y,z+a,y%2.6<1.2&&a%2<1?dark:blue,1.3)
 point(s*(8+a),y,z,blue,1.2)
 }
 }
 for(let z of [62,45,34,26,19,12]){
 for(let i=0;i<800;i++)point(s*(6+rand()*.21),rand()*3.8,z+rand()*.22,dark,1.6)
 for(let i=0;i<4600;i++){
 let x=rand()*2-1,y=rand()*2-1,d=rand()*2-1
 if(x*x+y*y+d*d<1)point(s*6+x*1.95,4.7+y*2.46,z+d*2,rand()<.45?dark:blue,1+rand())
 }
 }
 }
}
c.globalAlpha=1
for(let [x,z,h] of [[0,23,1.55],[3.48,11,1.69],[-3.36,8.35,1.58]]){
 let w=1.02
 if(lidar){
 for(let i=0;i<12500;i++){
 let a=rand()*2-1,b=rand(),d=rand()*4
 let roof=.86+(h-.86)*Math.min(1,d*1.25,(4-d)*1.3)
 let side=rand()<.38
 if(side)a=Math.sign(a)
 let y=.19+b*(roof-.19)
 if(!side&&rand()<.67){d=0;y=.21+b*.74}
 else if(!side){y=roof}
 c.globalAlpha=.5+.5*rand()
 point(x+a*.95*(y>1?.85:1),y,z+d,y>.99&&y<h-.02?dark:y<.45?dark:blue,1.6)
 if(i<600)point(x+Math.sign(a)*(.57+rand()*.32),.61+rand()*.12,z-.02,orange,1.7)
 if(i<1000)point(x+Math.sign(a)*(.62+rand()*.26),rand()*.34,z+.1,dark,1.7)
 }
 c.globalAlpha=1
 }
 if(boxes){
 const face=d=>[[x-w,0,d],[x+w,0,d],[x+w,h+.14,d],[x-w,h+.14,d],[x-w,0,d]]
 let a=face(z-.16),b=face(z+4.2)
 path(a,orange,1.8);path(b,orange,1.2)
 for(let i=0;i<4;i++)path([a[i],b[i]],orange,1.3)
 let [u,v]=P(...b[3]);c.fillStyle=orange;c.fillRect(u,v-21,48,20);c.fillStyle='white';c.font='bold 13px monospace';c.fillText('CAR',u+12,v-6)
 }
}
}
toggles.forEach(t=>t.onchange=draw);draw()
