pkgbuild --component ./build/Release/Enmerkar.app --install-location "/Library/Input Methods" --sign "Developer ID Installer: Robin Leroy" Enmerkar.app.pkg
mkdir build/fonts_pkg
mkdir build/fonts_pkg/Library
mkdir build/fonts_pkg/Library/Fonts
cp fonts/*.ttf build/fonts_pkg/Library/Fonts
pkgbuild --identifier com.mockingbirdnest.inputmethods.Enmerkar.fonts --version 1.0 --root ./build/fonts_pkg/ --sign "Developer ID Installer: Robin Leroy" Enmerkar.fonts.pkg
productbuild --package Enmerkar.app.pkg --package Enmerkar.fonts.pkg --sign "Developer ID Installer: Robin Leroy" Enmerkar.pkg
xcrun notarytool submit Enmerkar.pkg --apple-id "egg.robin.leroy@gmail.com" --team-id "ZWWLMXTD64" --wait --progress
xcrun stapler staple Enmerkar.pkg
