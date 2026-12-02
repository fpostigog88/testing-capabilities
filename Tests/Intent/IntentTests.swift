import XCTest
import UIKit
import AppIntents
@testable import LocalEnhance

final class IntentTests: XCTestCase {
    func testEnhancePhotoIntentReturnsJPEG() async throws {
        let format = UIGraphicsImageRendererFormat()
        format.scale = 1
        let source = UIGraphicsImageRenderer(size: CGSize(width: 256, height: 256), format: format).pngData { ctx in
            UIColor.darkGray.setFill()
            ctx.fill(CGRect(x: 0, y: 0, width: 256, height: 256))
            UIColor.yellow.setFill()
            ctx.fill(CGRect(x: 50, y: 100, width: 12, height: 8))
        }
        var intent = EnhancePhotoIntent()
        intent.photo = IntentFile(data: source, filename: "Night.png", type: .png)
        let result = try await intent.perform()
        let file = try XCTUnwrap(result.value)
        XCTAssertEqual(file.filename, "Enhanced.jpg")
        XCTAssertEqual(Array(file.data.prefix(2)), [0xff, 0xd8])
        let image = try XCTUnwrap(UIImage(data: file.data)?.cgImage)
        XCTAssertEqual(image.width, 256)
        XCTAssertEqual(image.height, 256)
    }
}
