import AVFoundation
import CoreImage
// uso: montage <plan.txt> <salida.mp4> <ancho> <alto>
// plan.txt: ruta|inicio|duración|grado   (grado: log = material plano de Sony/Osmo, std = móvil)
let a = CommandLine.arguments
let lines = try! String(contentsOfFile: a[1]).split(separator: "\n").map { $0.split(separator: "|").map(String.init) }
let outURL = URL(fileURLWithPath: a[2]); let W = Double(a[3])!, H = Double(a[4])!
try? FileManager.default.removeItem(at: outURL)
let comp = AVMutableComposition()
let track = comp.addMutableTrack(withMediaType: .video, preferredTrackID: kCMPersistentTrackID_Invalid)!
var cursor = CMTime.zero
var segs: [(start: Double, end: Double, grade: String, size: CGSize, tf: CGAffineTransform)] = []
let ts: CMTimeScale = 600
for l in lines where l.count >= 4 {
  let asset = AVURLAsset(url: URL(fileURLWithPath: l[0]))
  let src = asset.tracks(withMediaType: .video)[0]
  let r = CMTimeRange(start: CMTime(seconds: Double(l[1])!, preferredTimescale: ts), duration: CMTime(seconds: Double(l[2])!, preferredTimescale: ts))
  try! track.insertTimeRange(r, of: src, at: cursor)
  segs.append((cursor.seconds, (cursor + r.duration).seconds, l[3], src.naturalSize, src.preferredTransform))
  cursor = cursor + r.duration
}
let ctx = CIContext()
let vc = AVMutableVideoComposition(asset: comp) { req in
  let t = req.compositionTime.seconds
  let seg = segs.first { t >= $0.start - 0.001 && t < $0.end } ?? segs.last!
  var img = req.sourceImage
  // escalar a pantalla completa (cover)
  let e = img.extent
  let s = max(W / e.width, H / e.height)
  img = img.transformed(by: CGAffineTransform(scaleX: s, y: s))
  let e2 = img.extent
  img = img.transformed(by: CGAffineTransform(translationX: -e2.origin.x - (e2.width - W) / 2, y: -e2.origin.y - (e2.height - H) / 2))
  img = img.cropped(to: CGRect(x: 0, y: 0, width: W, height: H))
  // color
  let log = seg.grade == "log"
  img = img.applyingFilter("CIToneCurve", parameters: [
    "inputPoint0": CIVector(x: 0, y: 0),
    "inputPoint1": CIVector(x: 0.25, y: log ? 0.15 : 0.22),
    "inputPoint2": CIVector(x: 0.5, y: log ? 0.5 : 0.5),
    "inputPoint3": CIVector(x: 0.75, y: log ? 0.84 : 0.79),
    "inputPoint4": CIVector(x: 1, y: 1)])
  img = img.applyingFilter("CIColorControls", parameters: ["inputSaturation": log ? 1.35 : 1.12, "inputContrast": log ? 1.08 : 1.02, "inputBrightness": log ? -0.01 : 0])
  img = img.applyingFilter("CIVibrance", parameters: ["inputAmount": log ? 0.35 : 0.15])
  // fundido a negro al principio y al final del montaje (bucle suave)
  let total = segs.last!.end
  let f = 1.0; _ = total
  if f < 1 { img = img.applyingFilter("CIColorControls", parameters: ["inputBrightness": -(1 - f)]) }
  req.finish(with: img, context: ctx)
}
vc.renderSize = CGSize(width: W, height: H)
vc.frameDuration = CMTime(value: 1, timescale: 25)
// Escritura con bitrate controlado (argumento 5, en kbps)
let kbps = Double(a.count > 5 ? a[5] : "2500")!
let reader = try! AVAssetReader(asset: comp)
let out = AVAssetReaderVideoCompositionOutput(videoTracks: comp.tracks(withMediaType: .video), videoSettings: [kCVPixelBufferPixelFormatTypeKey as String: kCVPixelFormatType_32BGRA])
out.videoComposition = vc; reader.add(out)
let writer = try! AVAssetWriter(outputURL: outURL, fileType: .mp4)
writer.shouldOptimizeForNetworkUse = true
let inp = AVAssetWriterInput(mediaType: .video, outputSettings: [
  AVVideoCodecKey: AVVideoCodecType.h264, AVVideoWidthKey: W, AVVideoHeightKey: H,
  AVVideoCompressionPropertiesKey: [AVVideoAverageBitRateKey: kbps * 1000, AVVideoProfileLevelKey: AVVideoProfileLevelH264HighAutoLevel, AVVideoMaxKeyFrameIntervalKey: 50]])
inp.expectsMediaDataInRealTime = false; writer.add(inp)
reader.startReading(); writer.startWriting(); writer.startSession(atSourceTime: .zero)
let q = DispatchQueue(label: "w"); let sem = DispatchSemaphore(value: 0)
inp.requestMediaDataWhenReady(on: q) {
  while inp.isReadyForMoreMediaData {
    if let sb = out.copyNextSampleBuffer() { inp.append(sb) } else { inp.markAsFinished(); writer.finishWriting { sem.signal() }; return }
  }
}
sem.wait()
print(writer.status == .completed ? "ok \(cursor.seconds)s" : "error \(String(describing: writer.error)) \(String(describing: reader.error))")
