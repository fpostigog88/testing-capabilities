import UIKit
import CoreML
import CoreImage
import CoreVideo

enum EnhanceError: LocalizedError {
    case invalidImage, missingModel, invalidModel, invalidOutput, allocation
    var errorDescription: String? {
        switch self {
        case .invalidImage: return "Cannot decode photo."
        case .missingModel: return "AI model not bundled."
        case .invalidModel: return "Unexpected model interface."
        case .invalidOutput: return "Invalid model output."
        case .allocation: return "Image buffer allocation failed."
        }
    }
}
actor Enhancer {
    static let shared = Enhancer()
    private var cached: MLModel?
    private let ci = CIContext()
    private let tile = 512, halo = 64

    private func model() throws -> MLModel {
        if let cached { return cached }
        guard let url = Bundle.main.url(forResource: "RealESRGAN_x4", withExtension: "mlmodelc") else { throw EnhanceError.missingModel }
        let config = MLModelConfiguration()
        config.computeUnits = .all
        let m = try MLModel(contentsOf: url, configuration: config)
        cached = m
        return m
    }
    private func renderer(_ w: Int, _ h: Int) -> UIGraphicsImageRenderer {
        let f = UIGraphicsImageRendererFormat()
        f.scale = 1
        f.opaque = true
        return UIGraphicsImageRenderer(size: CGSize(width: w, height: h), format: f)
    }
    private func buffer(_ image: CGImage) throws -> CVPixelBuffer {
        var result: CVPixelBuffer?
        let attrs = [kCVPixelBufferCGImageCompatibilityKey: true, kCVPixelBufferCGBitmapContextCompatibilityKey: true] as CFDictionary
        guard CVPixelBufferCreate(kCFAllocatorDefault, tile, tile, kCVPixelFormatType_32BGRA, attrs, &result) == kCVReturnSuccess, let result else { throw EnhanceError.allocation }
        CVPixelBufferLockBaseAddress(result, [])
        defer { CVPixelBufferUnlockBaseAddress(result, []) }
        guard let ctx = CGContext(data: CVPixelBufferGetBaseAddress(result), width: tile, height: tile, bitsPerComponent: 8, bytesPerRow: CVPixelBufferGetBytesPerRow(result), space: CGColorSpaceCreateDeviceRGB(), bitmapInfo: CGBitmapInfo.byteOrder32Little.rawValue | CGImageAlphaInfo.premultipliedFirst.rawValue) else { throw EnhanceError.allocation }
        ctx.draw(image, in: CGRect(x: 0, y: 0, width: tile, height: tile))
        return result
    }
    func enhance(_ data: Data) throws -> Data {
        guard let raw = UIImage(data: data), let original = raw.cgImage else { throw EnhanceError.invalidImage }
        let swapped = [UIImage.Orientation.left, .right, .leftMirrored, .rightMirrored].contains(raw.imageOrientation)
        let width = swapped ? original.height : original.width
        let height = swapped ? original.width : original.height
        let normalized = renderer(width, height).image { _ in
            raw.draw(in: CGRect(x: 0, y: 0, width: width, height: height))
        }
        let factor = max(1.0, Double(tile) / Double(min(width, height)))
        let w = Int(ceil(Double(width) * factor)), h = Int(ceil(Double(height) * factor))
        let working = factor == 1 ? normalized : renderer(w, h).image { _ in normalized.draw(in: CGRect(x: 0, y: 0, width: w, height: h)) }
        guard let source = working.cgImage else { throw EnhanceError.invalidImage }
        let model = try model()
        guard let input = model.modelDescription.inputDescriptionsByName.first(where: { $0.value.type == .image }),
              input.value.imageConstraint?.pixelsWide == tile, input.value.imageConstraint?.pixelsHigh == tile,
              let output = model.modelDescription.outputDescriptionsByName.first(where: { $0.value.type == .image }) else { throw EnhanceError.invalidModel }
        let stride = tile - halo * 2
        var failure: Error?
        let restored = renderer(w, h).image { _ in
            for y in Swift.stride(from: 0, to: h, by: stride) {
                for x in Swift.stride(from: 0, to: w, by: stride) {
                    if failure != nil { return }
                    do {
                        try autoreleasepool {
                            try Task.checkCancellation()
                            let tw = min(stride, w-x), th = min(stride, h-y)
                            let sx = max(0, min(x-halo, w-tile)), sy = max(0, min(y-halo, h-tile))
                            guard let patch = source.cropping(to: CGRect(x:sx,y:sy,width:tile,height:tile)) else { throw EnhanceError.invalidImage }
                            let features = try MLDictionaryFeatureProvider(dictionary: [input.key: MLFeatureValue(pixelBuffer: try buffer(patch))])
                            let prediction = try model.prediction(from: features)
                            guard let pb = prediction.featureValue(for: output.key)?.imageBufferValue else { throw EnhanceError.invalidOutput }
                            let im = CIImage(cvPixelBuffer: pb)
                            guard let enhanced = ci.createCGImage(im, from: im.extent), enhanced.width == tile*4, enhanced.height == tile*4,
                                  let core = enhanced.cropping(to: CGRect(x:(x-sx)*4,y:(y-sy)*4,width:tw*4,height:th*4)) else { throw EnhanceError.invalidOutput }
                            UIImage(cgImage: core).draw(in: CGRect(x:x,y:y,width:tw,height:th))
                        }
                    } catch { failure = error; return }
                }
            }
        }
        if let failure { throw failure }
        let final = factor == 1 ? restored : renderer(width,height).image { _ in restored.draw(in: CGRect(x:0,y:0,width:width,height:height)) }
        guard let jpeg = final.jpegData(compressionQuality: 0.96) else { throw EnhanceError.invalidOutput }
        return jpeg
    }
}
