// Draws one page of a PDF the way Preview shows it, filled form fields included.
// swift render.swift <in.pdf> <page, from 1> <dpi> <out.png>
import AppKit
import PDFKit

let args = CommandLine.arguments
let page = PDFDocument(url: URL(fileURLWithPath: args[1]))!.page(at: Int(args[2])! - 1)!
let zoom = CGFloat(Double(args[3])! / 72), box = page.bounds(for: .mediaBox)
let bitmap = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: Int(box.width * zoom), pixelsHigh: Int(box.height * zoom),
    bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0)!
let context = NSGraphicsContext(bitmapImageRep: bitmap)!
NSGraphicsContext.current = context
context.cgContext.setFillColor(.white)
context.cgContext.fill(CGRect(x: 0, y: 0, width: bitmap.pixelsWide, height: bitmap.pixelsHigh))
context.cgContext.scaleBy(x: zoom, y: zoom)
page.draw(with: .mediaBox, to: context.cgContext)
try! bitmap.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: args[4]))
