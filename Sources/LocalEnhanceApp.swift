import SwiftUI
import UIKit
import PhotosUI
import Photos

@main struct LocalEnhanceApp: App {
    var body: some Scene { WindowGroup { ContentView() } }
}
struct ContentView: View {
    @State private var selection: PhotosPickerItem?
    @State private var original: Data?
    @State private var enhanced: Data?
    @State private var busy = false
    @State private var showOriginal = false
    @State private var status = "Choose a photo."
    var body: some View {
        NavigationStack {
            VStack(spacing: 18) {
                if let data = showOriginal ? original : (enhanced ?? original), let image = UIImage(data:data) {
                    Image(uiImage:image).resizable().scaledToFit().frame(maxWidth:.infinity,maxHeight:.infinity)
                } else {
                    ContentUnavailableView("No Photo", systemImage:"photo", description:Text("Private full-image AI restoration."))
                }
                if busy { ProgressView("Processing locally…") }
                if enhanced != nil { Toggle("Show original", isOn:$showOriginal) }
                Text(status).font(.footnote).foregroundStyle(.secondary)
                PhotosPicker(selection:$selection,matching:.images) { Label("Choose Photo",systemImage:"photo.on.rectangle") }.buttonStyle(.bordered).disabled(busy)
                Button("Enhance Photo") { Task { await run() } }.buttonStyle(.borderedProminent).disabled(original == nil || busy)
                Button("Save Enhanced Copy") { Task { await save() } }.buttonStyle(.bordered).disabled(enhanced == nil || busy)
            }.padding().navigationTitle("LocalEnhance").onChange(of:selection) { _, item in
                Task {
                    busy = true
                    defer { busy = false }
                    original = nil; enhanced = nil; showOriginal = false
                    do {
                        original = try await item?.loadTransferable(type:Data.self)
                        status = original == nil ? "Could not load photo." : "Ready."
                    } catch { status = error.localizedDescription }
                }
            }
        }
    }
    @MainActor private func run() async {
        guard let original else { return }
        busy = true; enhanced = nil; showOriginal = false
        defer { busy = false }
        do {
            enhanced = try await Enhancer.shared.enhance(original)
            status = "Enhanced locally. Original unchanged."
        } catch { status = error.localizedDescription }
    }
    @MainActor private func save() async {
        guard let enhanced else { return }
        busy = true
        defer { busy = false }
        let auth = await PHPhotoLibrary.requestAuthorization(for:.addOnly)
        guard auth == .authorized || auth == .limited else { status = "Photo library access denied."; return }
        do {
            try await PHPhotoLibrary.shared().performChanges {
                PHAssetCreationRequest.forAsset().addResource(with:.photo,data:enhanced,options:nil)
            }
            status = "Saved enhanced copy."
        } catch { status = error.localizedDescription }
    }
}
