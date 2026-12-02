import XCTest

final class PhotoFlow: XCTestCase {
    func capture(_ name: String) {
        let attachment = XCTAttachment(screenshot: XCUIScreen.main.screenshot())
        attachment.name = name
        attachment.lifetime = .keepAlways
        add(attachment)
    }

    @MainActor func testPickEnhanceAndSave() throws {
        executionTimeAllowance = 3000
        continueAfterFailure = false
        let app = XCUIApplication()
        app.launch()
        let choose = app.buttons["Choose Photo"]
        XCTAssertTrue(choose.waitForExistence(timeout: 30))
        choose.tap()
        let photos = app.images.matching(identifier: "PXGGridLayout-Info")
        let first = photos.firstMatch
        XCTAssertTrue(first.waitForExistence(timeout: 30), app.debugDescription)
        first.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.5)).tap()
        let ready = app.staticTexts["Ready."]
        XCTAssertTrue(ready.waitForExistence(timeout: 30), app.debugDescription)
        capture("Before")
        app.buttons["Enhance Photo"].tap()
        // Avoid repeated accessibility snapshots while simulator inference is CPU-bound.
        Thread.sleep(forTimeInterval: 1800)
        let done = app.staticTexts["Enhanced locally. Original unchanged."]
        XCTAssertTrue(done.waitForExistence(timeout: 2400), app.debugDescription)
        capture("After")
        app.buttons["Save Enhanced Copy"].tap()
        XCTAssertTrue(app.staticTexts["Saved enhanced copy."].waitForExistence(timeout: 45), app.debugDescription)
        capture("Saved")
    }
}
