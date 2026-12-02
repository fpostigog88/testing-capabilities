import AppIntents
import UniformTypeIdentifiers

struct EnhancePhotoIntent: AppIntent {
    static var title: LocalizedStringResource = "Enhance Photo"
    static var description = IntentDescription("Restore the full photo locally and return a new JPEG at original resolution.")
    static var openAppWhenRun = false
    @Parameter(title: "Photo", supportedTypeIdentifiers: ["public.image"]) var photo: IntentFile
    static var parameterSummary: some ParameterSummary { Summary("Enhance \(\.$photo)") }
    func perform() async throws -> some IntentResult & ReturnsValue<IntentFile> {
        let result = try await Enhancer.shared.enhance(photo.data)
        return .result(value: IntentFile(data: result, filename: "Enhanced.jpg", type: .jpeg))
    }
}
struct LocalEnhanceShortcuts: AppShortcutsProvider {
    static var appShortcuts: [AppShortcut] {
        AppShortcut(intent: EnhancePhotoIntent(), phrases: ["Enhance a photo with \(.applicationName)"], shortTitle: "Enhance Photo", systemImageName: "wand.and.stars")
    }
}
