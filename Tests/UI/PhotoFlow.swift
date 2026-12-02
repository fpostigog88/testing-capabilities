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
        let leaves = app.descendants(matching: .any).matching(NSPredicate(
            format: "label BEGINSWITH[c] 'Photo,' AND NOT (label CONTAINS[c] ', Photo,')"))
        guard leaves.firstMatch.waitForExistence(timeout: 30) else {
            capture("Picker")
            XCTFail("No thumbnail: " + app.debugDescription)
            return
        }
        let candidates = leaves.allElementsBoundByIndex.filter { $0.isHittable }
        guard let photo = candidates.sorted(by: { ($0.frame.minY, $0.frame.minX) < ($1.frame.minY, $1.frame.minX) }).first else {
            capture("Picker")
            XCTFail("No tappable thumbnail: " + app.debugDescription)
            return
        }
        photo.tap()
        let ready = app.staticTexts["Ready."]
        XCTAssertTrue(ready.waitForExistence(timeout: 30), app.debugDescription)
        capture("Before")
        app.buttons["Enhance Photo"].tap()
        let done = app.staticTexts["Enhanced locally. Original unchanged."]
        XCTAssertTrue(done.waitForExistence(timeout: 2400), app.debugDescription)
        capture("After")
        app.buttons["Save Enhanced Copy"].tap()
        XCTAssertTrue(app.staticTexts["Saved enhanced copy."].waitForExistence(timeout: 45), app.debugDescription)
        capture("Saved")
    }
}
