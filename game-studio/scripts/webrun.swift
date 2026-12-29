// webrun: opens a web game in the Mac's own WebKit (the engine Safari uses), drives it and takes pictures. Nothing to install.
//   swift webrun.swift URL [--size 1280x720] [--ready "JS expression"] [--js "code" | --jsfile f.js] [--shot out.png]
//                      [--shots 6 --every 250] [--timeout 20]
// --ready waits until the expression is true. --js runs as an async function body; its return value is printed as JSON.
// --shots N takes N pictures, --every ms apart, named out-1.png, out-2.png ... Page errors and console output are printed.
// Exit code: 0 fine, 1 page error, script failure or timeout.
import AppKit
import WebKit

var a = Array(CommandLine.arguments.dropFirst())
func opt(_ n: String) -> String? { guard let i = a.firstIndex(of: n), i + 1 < a.count else { return nil }; let v = a[i + 1]; a.removeSubrange(i...(i + 1)); return v }
let size = (opt("--size") ?? "1280x720").split(separator: "x").compactMap { Double($0) }
let ready = opt("--ready"), shot = opt("--shot"), timeout = Double(opt("--timeout") ?? "20") ?? 20
let shots = Int(opt("--shots") ?? "1") ?? 1, every = Double(opt("--every") ?? "250") ?? 250
var js = opt("--js"); if let f = opt("--jsfile") { js = try? String(contentsOfFile: f, encoding: .utf8) }
guard size.count == 2, let page = a.first.flatMap({ URL(string: $0) }) else { print("usage: webrun URL [options]"); exit(2) }

@MainActor final class Runner: NSObject, WKScriptMessageHandler, WKNavigationDelegate {
    var web: WKWebView!, win: NSWindow!, failed = false
    func start(_ url: URL) {
        let c = WKWebViewConfiguration(); c.userContentController.add(self, name: "log"); c.websiteDataStore = .nonPersistent()
        c.preferences.inactiveSchedulingPolicy = .none
        c.userContentController.addUserScript(WKUserScript(source: """
          for (const k of ['log','warn','error']) { const o = console[k]; console[k] = (...x) => { window.webkit.messageHandlers.log.postMessage([k, x.map(v => { try { return typeof v === 'string' ? v : v instanceof Error ? v.stack || v.message : JSON.stringify(v) } catch { return String(v) } }).join(' ')]); o.apply(console, x) } }
          addEventListener('error', e => window.webkit.messageHandlers.log.postMessage(['page error', (e.message || 'could not load ' + (e.target && (e.target.src || e.target.href))) + ' ' + (e.filename || '') + ':' + (e.lineno || '')]), true);
          addEventListener('unhandledrejection', e => window.webkit.messageHandlers.log.postMessage(['page error', 'unhandled: ' + (e.reason && e.reason.stack || e.reason)]));
          """, injectionTime: .atDocumentStart, forMainFrameOnly: true))
        let r = NSRect(x: 0, y: 0, width: size[0], height: size[1])
        web = WKWebView(frame: r, configuration: c); web.navigationDelegate = self
        win = NSWindow(contentRect: r, styleMask: [.borderless], backing: .buffered, defer: false)
        win.contentView = web; win.ignoresMouseEvents = true; win.level = NSWindow.Level(rawValue: Int(CGWindowLevelForKey(.desktopWindow)) - 1); win.orderBack(nil)
        web.load(URLRequest(url: url, cachePolicy: .reloadIgnoringLocalCacheData))
        DispatchQueue.main.asyncAfter(deadline: .now() + timeout) { print("TIMEOUT after \(timeout) s"); exit(1) }
    }
    func userContentController(_ c: WKUserContentController, didReceive m: WKScriptMessage) {
        guard let p = m.body as? [String], p.count == 2 else { return }
        print("[\(p[0])] \(p[1])"); if p[0] == "page error" { failed = true }
    }
    func webView(_ w: WKWebView, didFail n: WKNavigation!, withError e: Error) { print("load failed: \(e.localizedDescription)"); exit(1) }
    func webView(_ w: WKWebView, didFailProvisionalNavigation n: WKNavigation!, withError e: Error) { print("load failed: \(e.localizedDescription)"); exit(1) }
    func webView(_ w: WKWebView, didFinish n: WKNavigation!) { Task { await go() } }
    func go() async {
        if let r = ready { while true {
            if let ok = try? await web.callAsyncJavaScript("return !!(\(r))", contentWorld: .page) as? Bool, ok { break }
            try? await Task.sleep(for: .milliseconds(50))
        } }
        if let j = js {
            do { let v = try await web.callAsyncJavaScript("const r = await (async () => { \(j) })(); return r === undefined ? null : JSON.stringify(r)", contentWorld: .page)
                 if let t = v as? String { print(t) } }
            catch { print("script failed: \((error as NSError).userInfo["WKJavaScriptExceptionMessage"] ?? error.localizedDescription)"); failed = true }
        }
        if let p = shot { for i in 1...max(1, shots) {
            if i > 1 { try? await Task.sleep(for: .milliseconds(every)) }
            let cfg = WKSnapshotConfiguration(); cfg.snapshotWidth = NSNumber(value: size[0])
            guard let img = try? await web.takeSnapshot(configuration: cfg), let t = img.tiffRepresentation, let b = NSBitmapImageRep(data: t), let d = b.representation(using: .png, properties: [:]) else { print("no picture"); failed = true; break }
            let u = URL(fileURLWithPath: p), out = shots == 1 ? u : u.deletingPathExtension().deletingLastPathComponent().appendingPathComponent("\(u.deletingPathExtension().lastPathComponent)-\(i).png")
            do { try d.write(to: out); print("\(out.path) \(b.pixelsWide)x\(b.pixelsHigh)") } catch { print("cannot save: \(error.localizedDescription)"); failed = true }
        } }
        try? await Task.sleep(for: .milliseconds(60)); exit(failed ? 1 : 0)
    }
}
MainActor.assumeIsolated {
    let app = NSApplication.shared; app.setActivationPolicy(.prohibited)
    let r = Runner(); r.start(page); app.run()
}
