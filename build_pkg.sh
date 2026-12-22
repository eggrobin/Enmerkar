mkdir build/pkg
mkdir build/pkg/Library
mkdir build/pkg/Library/Fonts
mkdir build/pkg/Library/Input\ Methods
cp fonts/*.ttf build/pkg/Library/Fonts
(cd build/Release; tar cvzf - Enmerkar.app) | (cd build/pkg/Library/Input\ Methods; tar xvzf -)
pkgbuild --identifier com.mockingbirdnest.inputmethod.Enmerkar --version 3 --root ./build/pkg/ --analyze Enmerkar.plist
/usr/libexec/PlistBuddy -c 'set :Dict:BundleIsRelocatable false' Enmerkar.plist
pkgbuild --identifier com.mockingbirdnest.inputmethod.Enmerkar --version 3 --root ./build/pkg/ --component-plist Enmerkar.plist --sign "Developer ID Installer: Robin Leroy" Enmerkar.pkg 
xcrun notarytool submit Enmerkar.pkg --apple-id "egg.robin.leroy@gmail.com" --team-id "ZWWLMXTD64" --wait --progress
xcrun stapler staple Enmerkar.pkg
