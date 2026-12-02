import Foundation
import CoreML
import CoreVideo
import CoreGraphics

enum SmokeError: Error { case missingInterface, allocation, prediction }
let url = URL(fileURLWithPath: CommandLine.arguments[1])
let compiled = try MLModel.compileModel(at: url)
let cfg = MLModelConfiguration()
cfg.computeUnits = .all
let model = try MLModel(contentsOf: compiled, configuration: cfg)
guard let input = model.modelDescription.inputDescriptionsByName.first(where: { $0.value.type == .image }),
      input.value.imageConstraint?.pixelsWide == 512,
      input.value.imageConstraint?.pixelsHigh == 512,
      let output = model.modelDescription.outputDescriptionsByName.first(where: { $0.value.type == .image }) else { throw SmokeError.missingInterface }
var pixelBuffer: CVPixelBuffer?
guard CVPixelBufferCreate(kCFAllocatorDefault,512,512,kCVPixelFormatType_32BGRA,nil,&pixelBuffer) == kCVReturnSuccess, let pb = pixelBuffer else { throw SmokeError.allocation }
CVPixelBufferLockBaseAddress(pb, [])
if let base = CVPixelBufferGetBaseAddress(pb) {
    for y in 0..<512 {
        let row = base.advanced(by: y*CVPixelBufferGetBytesPerRow(pb)).assumingMemoryBound(to: UInt8.self)
        for x in 0..<512 {
            row[x*4] = UInt8(x%256)
            row[x*4+1] = UInt8(y%256)
            row[x*4+2] = UInt8((x+y)%256)
            row[x*4+3] = 255
        }
    }
}
CVPixelBufferUnlockBaseAddress(pb, [])
let provider = try MLDictionaryFeatureProvider(dictionary:[input.key:MLFeatureValue(pixelBuffer:pb)])
let result = try model.prediction(from:provider)
guard let restored = result.featureValue(for:output.key)?.imageBufferValue, CVPixelBufferGetWidth(restored)==2048, CVPixelBufferGetHeight(restored)==2048 else { throw SmokeError.prediction }
print("PASS: real Core ML inference on synthetic 512x512 image, 2048x2048 output")
