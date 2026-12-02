import XCTest

final class PhotoFlow: XCTestCase {
    func capture(_ name: String) {
        let attachment = XCTAttachment(screenshot: XCUIScreen.main.screenshot())
        attachment.name = name
        attachment.lifetime = .keepAlways
        add(attachment)
    }

    @MainActor func testPickEnhanceAndSave() throws {
        let app = XCUIApplication()
        app.launch()
        let choose = app.buttons["Choose Photo"]
        XCTAssertTrue(choose.waitForExistence(timeout: 30))
        choose.tap()
        let grid = app.scrollViews["PhotosGridView"]
        let cells = grid.cells
        let first = cells.firstMatch
        let fallback = app.descendants(matching: .any).matching(NSPredicate(format: "label BEGINSWITH[c] 'Photo,' OR label BEGINSWITH[c] 'Screenshot,'")).firstMatch
        if first.waitForExistence(timeout: 8) {
            first.tap()
        } else if fallback.waitForExistence(timeout: 8) {
            fallback.tap()
        } else {
            capture("Picker")
            XCTFail("Seeded photo unavailable: " + app.debugDescription)
            return
        }
        let ready = app.staticTexts["Ready."]
        XCTAssertTrue(ready.waitForExistence(timeout: 30), app.debugDescription)
        capture("Before")
        app.buttons["Enhance Photo"].tap()
        let done = app.staticTexts["Enhanced locally. Original unchanged."]
        XCTAssertTrue(done.waitForExistence(timeout: 600), app.debugDescription)
        capture("After")
        app.buttons["Save Enhanced Copy"].tap()
        XCTAssertTrue(app.staticTexts["Saved enhanced copy."].waitForExistence(timeout: 45), app.debugDescription)
        capture("Saved")
    }
}
