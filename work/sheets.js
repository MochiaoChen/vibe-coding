function weeklyBook(data){
 const archive=__BOOK__,key="xl/worksheets/sheet1.xml"
 const book=new DOMParser().parseFromString(archive[key],"application/xml")
 function cell(id,value,type){
   const c=book.querySelector('c[r="'+id+'"]')
   const v=c.querySelector('v')||c.appendChild(book.createElementNS(c.namespaceURI,'v'))
   if(type)c.setAttribute('t',type);else c.removeAttribute('t')
   v.textContent=String(value)
 }
 const values=[]
 data.forEach(({kind,x},i)=>{
   if(kind==='empty')return
   if(kind!=='ok')throw Error('请先检查第 '+(i+2)+' 行。只填正数，缺席就删空。')
   values.push(x)
   cell('B'+(i+2),x)
   cell('C'+(i+2),'计入','str')
 })
 if(values.length)cell('D2',avg(values))
 archive[key]=new XMLSerializer().serializeToString(book)
 return xlsxArchive(archive)
}
function xlsxArchive(parts){
 const encoder=new TextEncoder(),files=[],index=[]
 let size=0,directoryBytes=0
 for(const [name,xml] of Object.entries(parts)){
   const path=encoder.encode(name),data=encoder.encode(xml)
   let crc=0xffffffff
   for(let x of data){
     crc^=x
     for(let n=0;n<8;n++)crc=(crc>>>1)^((crc&1)?0xedb88320:0)
   }
   const local=new DataView(new ArrayBuffer(30))
   local.setUint32(0,0x04034b50,true);local.setUint16(4,20,true)
   local.setUint16(12,33,true);local.setUint32(14,crc^0xffffffff,true)
   local.setUint32(18,data.length,true);local.setUint32(22,data.length,true);local.setUint16(26,path.length,true)
   const entry=new DataView(new ArrayBuffer(46))
   entry.setUint32(0,0x02014b50,true);entry.setUint16(4,20,true)
   new Uint8Array(entry.buffer).set(new Uint8Array(local.buffer,4),6)
   entry.setUint32(42,size,true)
   files.push(local,path,data)
   index.push(entry,path)
   size+=30+path.length+data.length
   directoryBytes+=46+path.length
 }
 const end=new DataView(new ArrayBuffer(22))
 end.setUint32(0,0x06054b50,true)
 for(const n of [8,10])end.setUint16(n,index.length/2,true)
 end.setUint32(12,directoryBytes,true);end.setUint32(16,size,true)
 return new Blob([...files,...index,end],{type:'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'})
}
$('saveSheet').onclick=()=>{
 const button=document.createElement('a')
 try{
   button.href=URL.createObjectURL(weeklyBook(read().map(parse)))
   button.download='本周训练.xlsx'
   document.body.append(button);button.click();button.remove()
   setTimeout(()=>URL.revokeObjectURL(button.href),30000)
   $('exportState').textContent='请从下载记录打开刚存的那份，文件名末尾可能多出 (1)。按周改名，重开后核对平均值。'
 }catch(error){$('exportState').textContent=error.message}
}
