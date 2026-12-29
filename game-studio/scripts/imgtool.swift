// imgtool: cheap, objective image checks for the render and game critics.
// Run: swift imgtool.swift <command> ...      (macOS only, nothing to install)
//
//   sheet OUT.jpg [--cols N] [--cell W] [--bg #hex] FILES...   labelled contact sheet
//   crop IN OUT x y w h [--scale S]                            crop (pixels, top-left origin), nearest-neighbour upscale
//   palette FILE [--n 8]                                       dominant colours with share, plus light and colour stats
//   match FILE --hex "#a,#b,..." [--tol 14]                    share of the picture close to a palette (CIELAB distance)
//   pixelgrid FILE --size N [--tol 6]                          share of NxN blocks that are one flat colour, and colour count
//   diff A B [--out heat.png]                                  how much two same-size pictures differ
import AppKit
import CoreGraphics
import ImageIO
import UniformTypeIdentifiers

struct Bitmap { var w: Int, h: Int, px: [UInt8] }

func die(_ m: String) -> Never { FileHandle.standardError.write(Data((m + "\n").utf8)); exit(2) }

func loadCG(_ path: String) -> CGImage {
    guard let s = CGImageSourceCreateWithURL(URL(fileURLWithPath: path) as CFURL, nil),
          let i = CGImageSourceCreateImageAtIndex(s, 0, nil) else { die("cannot read image: \(path)") }
    return i
}
func bitmap(_ img: CGImage, maxSide: Int? = nil) -> Bitmap {
    var w = img.width, h = img.height
    if let m = maxSide, max(w, h) > m { let k = Double(m) / Double(max(w, h)); w = max(1, Int(Double(w) * k)); h = max(1, Int(Double(h) * k)) }
    var px = [UInt8](repeating: 0, count: w * h * 4)
    px.withUnsafeMutableBytes { b in
        let c = CGContext(data: b.baseAddress, width: w, height: h, bitsPerComponent: 8, bytesPerRow: w * 4,
                          space: CGColorSpace(name: CGColorSpace.sRGB)!, bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
        c.interpolationQuality = maxSide == nil ? .none : .medium
        c.draw(img, in: CGRect(x: 0, y: 0, width: w, height: h))
    }
    return Bitmap(w: w, h: h, px: px)
}
func save(_ img: CGImage, _ path: String) {
    let ext = (path as NSString).pathExtension.lowercased()
    let type = (ext == "jpg" || ext == "jpeg") ? UTType.jpeg : UTType.png
    try? FileManager.default.createDirectory(at: URL(fileURLWithPath: path).deletingLastPathComponent(), withIntermediateDirectories: true)
    guard let d = CGImageDestinationCreateWithURL(URL(fileURLWithPath: path) as CFURL, type.identifier as CFString, 1, nil) else { die("cannot write \(path)") }
    CGImageDestinationAddImage(d, img, [kCGImageDestinationLossyCompressionQuality: 0.88] as CFDictionary)
    if !CGImageDestinationFinalize(d) { die("cannot write \(path)") }
}
func context(_ w: Int, _ h: Int) -> CGContext {
    CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: 0,
              space: CGColorSpace(name: CGColorSpace.sRGB)!, bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
}
func rgb(_ hex: String) -> (Double, Double, Double) {
    let s = hex.trimmingCharacters(in: CharacterSet(charactersIn: "# "))
    guard s.count == 6, let v = Int(s, radix: 16) else { die("bad colour: \(hex)") }
    return (Double(v >> 16 & 255), Double(v >> 8 & 255), Double(v & 255))
}
func lab(_ r: Double, _ g: Double, _ b: Double) -> (Double, Double, Double) {
    func lin(_ c: Double) -> Double { let x = c / 255; return x <= 0.04045 ? x / 12.92 : pow((x + 0.055) / 1.055, 2.4) }
    let (R, G, B) = (lin(r), lin(g), lin(b))
    func f(_ t: Double) -> Double { t > 0.008856 ? cbrt(t) : 7.787 * t + 16.0 / 116 }
    let x = f((0.4124 * R + 0.3576 * G + 0.1805 * B) / 0.95047), y = f(0.2126 * R + 0.7152 * G + 0.0722 * B), z = f((0.0193 * R + 0.1192 * G + 0.9505 * B) / 1.08883)
    return (116 * y - 16, 500 * (x - y), 200 * (y - z))
}
func dist(_ a: (Double, Double, Double), _ b: (Double, Double, Double)) -> Double {
    let d = (a.0 - b.0, a.1 - b.1, a.2 - b.2); return (d.0 * d.0 + d.1 * d.1 + d.2 * d.2).squareRoot()
}

var args = Array(CommandLine.arguments.dropFirst())
guard let cmd = args.first else { die("usage: sheet | crop | palette | match | pixelgrid | diff") }
args.removeFirst()
func opt(_ name: String) -> String? {
    guard let i = args.firstIndex(of: name) else { return nil }
    guard i + 1 < args.count else { die("\(name) needs a value") }
    let v = args[i + 1]; args.removeSubrange(i...(i + 1)); return v
}
func number(_ name: String, _ fallback: Double) -> Double {
    guard let s = opt(name) else { return fallback }
    guard let v = Double(s), v > 0 else { die("\(name) needs a positive number") }
    return v
}

switch cmd {
case "sheet":
    let colsArg = opt("--cols").flatMap(Int.init), cell = Int(number("--cell", 480)), bg = rgb(opt("--bg") ?? "#1b1b1d")
    guard args.count >= 2 else { die("sheet OUT FILES...") }
    let out = args.removeFirst(), files = args
    let cols = max(1, colsArg ?? min(files.count, Int(Double(files.count).squareRoot().rounded(.up))))
    let imgs = files.map(loadCG)
    let gap = 10, label = 22
    let heights = imgs.map { Int(Double(cell) * Double($0.height) / Double($0.width)) }
    let rows = stride(from: 0, to: imgs.count, by: cols).map { Array($0..<min($0 + cols, imgs.count)) }
    let rowH = rows.map { r in r.map { heights[$0] }.max()! + label }
    let W = cols * cell + (cols + 1) * gap, H = rowH.reduce(0, +) + (rows.count + 1) * gap
    let c = context(W, H); c.interpolationQuality = .high
    c.setFillColor(red: bg.0 / 255, green: bg.1 / 255, blue: bg.2 / 255, alpha: 1); c.fill(CGRect(x: 0, y: 0, width: W, height: H))
    let light = lab(bg.0, bg.1, bg.2).0 > 55
    NSGraphicsContext.current = NSGraphicsContext(cgContext: c, flipped: false)
    let at: [NSAttributedString.Key: Any] = [.font: NSFont.monospacedSystemFont(ofSize: 12, weight: .medium), .foregroundColor: light ? NSColor.black : NSColor.white]
    var top = H - gap
    for (ri, r) in rows.enumerated() {
        for (ci, i) in r.enumerated() {
            let x = gap + ci * (cell + gap)
            c.draw(imgs[i], in: CGRect(x: x, y: top - heights[i], width: cell, height: heights[i]))
            let name = "\(i + 1)  \(((files[i] as NSString).lastPathComponent as NSString).deletingPathExtension)"
            (name as NSString).draw(in: CGRect(x: x, y: top - heights[i] - label + 2, width: cell, height: label - 4), withAttributes: at)
        }
        top -= rowH[ri] + gap
    }
    save(c.makeImage()!, out); print("\(out) \(W)x\(H), \(imgs.count) pictures")

case "crop":
    let s = Int(number("--scale", 1))
    guard args.count == 6, let x = Int(args[2]), let y = Int(args[3]), let w = Int(args[4]), let h = Int(args[5]) else { die("crop IN OUT x y w h") }
    guard let i = loadCG(args[0]).cropping(to: CGRect(x: x, y: y, width: w, height: h)) else { die("crop is outside the picture") }
    let c = context(i.width * s, i.height * s); c.interpolationQuality = .none
    c.draw(i, in: CGRect(x: 0, y: 0, width: i.width * s, height: i.height * s)); save(c.makeImage()!, args[1]); print(args[1])

case "palette":
    let n = Int(number("--n", 8))
    guard args.count == 1 else { die("palette FILE") }
    let b = bitmap(loadCG(args[0]), maxSide: 320)
    var pts: [(Double, Double, Double)] = [], src: [(Double, Double, Double)] = []
    var sat = 0.0
    for i in stride(from: 0, to: b.px.count, by: 4) {
        let p = (Double(b.px[i]), Double(b.px[i + 1]), Double(b.px[i + 2])); src.append(p); pts.append(lab(p.0, p.1, p.2))
        let mx = max(p.0, p.1, p.2), mn = min(p.0, p.1, p.2); sat += mx > 0 ? (mx - mn) / mx : 0
    }
    var cen = [pts[pts.count / 2]]                              // farthest-point start keeps small accents
    while cen.count < n {
        var best = 0, bd = -1.0
        for i in stride(from: 0, to: pts.count, by: 7) { let d = cen.map { dist($0, pts[i]) }.min()!; if d > bd { bd = d; best = i } }
        cen.append(pts[best])
    }
    var own = [Int](repeating: 0, count: pts.count)
    for _ in 0..<12 {
        var sum = [(Double, Double, Double, Double)](repeating: (0, 0, 0, 0), count: n)
        for i in 0..<pts.count {
            var k = 0, bd = Double.infinity
            for j in 0..<n { let d = dist(cen[j], pts[i]); if d < bd { bd = d; k = j } }
            own[i] = k; sum[k].0 += pts[i].0; sum[k].1 += pts[i].1; sum[k].2 += pts[i].2; sum[k].3 += 1
        }
        for j in 0..<n where sum[j].3 > 0 { cen[j] = (sum[j].0 / sum[j].3, sum[j].1 / sum[j].3, sum[j].2 / sum[j].3) }
    }
    var acc = [(Double, Double, Double, Double)](repeating: (0, 0, 0, 0), count: n)
    for i in 0..<pts.count { let k = own[i]; acc[k].0 += src[i].0; acc[k].1 += src[i].1; acc[k].2 += src[i].2; acc[k].3 += 1 }
    for a in acc.filter({ $0.3 > 0 }).sorted(by: { $0.3 > $1.3 }) {
        print(String(format: "#%02X%02X%02X  %4.1f%%", Int(a.0 / a.3), Int(a.1 / a.3), Int(a.2 / a.3), 100 * a.3 / Double(pts.count)))
    }
    let L = pts.map { $0.0 }.sorted(); func q(_ p: Double) -> Double { L[min(L.count - 1, Int(p * Double(L.count)))] }
    print(String(format: "lightness p5/p50/p95: %.0f / %.0f / %.0f   mean saturation: %.0f%%", q(0.05), q(0.5), q(0.95), 100 * sat / Double(pts.count)))

case "match":
    let tol = number("--tol", 14)
    guard let list = opt("--hex"), args.count == 1 else { die("match FILE --hex \"#a,#b\"") }
    let cols = list.split(separator: ",").map { h -> (String, (Double, Double, Double)) in let c = rgb(String(h)); return (String(h), lab(c.0, c.1, c.2)) }
    let b = bitmap(loadCG(args[0]), maxSide: 480); var hit = [Int](repeating: 0, count: cols.count), total = 0
    for i in stride(from: 0, to: b.px.count, by: 4) {
        let p = lab(Double(b.px[i]), Double(b.px[i + 1]), Double(b.px[i + 2])); total += 1
        let d = cols.map { dist($0.1, p) }; let k = d.indices.min { d[$0] < d[$1] }!; if d[k] <= tol { hit[k] += 1 }
    }
    for (i, c) in cols.enumerated() { print(String(format: "%@  %4.1f%%", c.0 as NSString, 100 * Double(hit[i]) / Double(total))) }
    print(String(format: "on palette (tolerance %.0f): %.1f%%", tol, 100 * Double(hit.reduce(0, +)) / Double(total)))

case "pixelgrid":
    let n = Int(number("--size", 4)), tol = Int(number("--tol", 6))
    guard args.count == 1 else { die("pixelgrid FILE --size N") }
    let b = bitmap(loadCG(args[0])); var flat = 0, blocks = 0; var seen = Set<Int>()
    for by in 0..<(b.h / n) { for bx in 0..<(b.w / n) {
        var lo = [255, 255, 255], hi = [0, 0, 0]
        for y in 0..<n { for x in 0..<n { let o = ((by * n + y) * b.w + bx * n + x) * 4
            for k in 0..<3 { let v = Int(b.px[o + k]); lo[k] = min(lo[k], v); hi[k] = max(hi[k], v) } } }
        blocks += 1; if (0..<3).allSatisfy({ hi[$0] - lo[$0] <= tol }) { flat += 1 }
        let o = ((by * n + n / 2) * b.w + bx * n + n / 2) * 4; seen.insert(Int(b.px[o]) << 16 | Int(b.px[o + 1]) << 8 | Int(b.px[o + 2]))
    } }
    print(String(format: "%dx%d, %d%% %d = canvas %dx%d%@", b.w, b.h, b.w, n, b.w / n, b.h / n, (b.w % n == 0 && b.h % n == 0) ? "" : "  (NOT a whole multiple)"))
    print(String(format: "flat blocks: %.2f%%   colours at block centres: %d", 100 * Double(flat) / Double(max(1, blocks)), seen.count))

case "diff":
    let out = opt("--out")
    guard args.count == 2 else { die("diff A B") }
    let a = bitmap(loadCG(args[0])), b = bitmap(loadCG(args[1]))
    guard a.w == b.w, a.h == b.h else { die("sizes differ: \(a.w)x\(a.h) and \(b.w)x\(b.h)") }
    var sum = 0.0, big = 0; var heat = [UInt8](repeating: 255, count: a.px.count)
    for i in stride(from: 0, to: a.px.count, by: 4) {
        let d = (abs(Int(a.px[i]) - Int(b.px[i])) + abs(Int(a.px[i + 1]) - Int(b.px[i + 1])) + abs(Int(a.px[i + 2]) - Int(b.px[i + 2]))) / 3
        sum += Double(d); if d > 12 { big += 1 }
        let v = UInt8(min(255, d * 4)); heat[i] = v; heat[i + 1] = v / 3; heat[i + 2] = 0
    }
    let count = Double(a.w * a.h)
    print(String(format: "mean difference: %.2f of 255   changed pixels: %.2f%%", sum / count, 100 * Double(big) / count))
    if let o = out {
        let img = heat.withUnsafeMutableBytes { p in CGContext(data: p.baseAddress, width: a.w, height: a.h, bitsPerComponent: 8, bytesPerRow: a.w * 4,
            space: CGColorSpace(name: CGColorSpace.sRGB)!, bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!.makeImage()! }
        save(img, o)
    }
default: die("unknown command \(cmd)")
}
