import PDFKit
import AppKit
let a=CommandLine.arguments
let d=PDFDocument(url:URL(fileURLWithPath:a[1]))!
for i in 0..<d.pageCount{let p=d.page(at:i)!
for (n,b) in [("media",PDFDisplayBox.mediaBox),("trim",.trimBox),("bleed",.bleedBox)]{let r=p.bounds(for:b);print(i+1,n,r.width/72*25.4,r.height/72*25.4)}
let r=p.bounds(for:.mediaBox);let s=4000/max(r.width,r.height)
let im=p.thumbnail(of:NSSize(width:r.width*s,height:r.height*s),for:.mediaBox)
let t=NSBitmapImageRep(data:im.tiffRepresentation!)!
try! t.representation(using:.jpeg,properties:[.compressionFactor:0.9])!.write(to:URL(fileURLWithPath:a[2]+"\(i+1).jpg"))
print(p.string ?? "")}
