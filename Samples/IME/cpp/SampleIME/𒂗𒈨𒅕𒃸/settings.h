#pragma once

#include <cstdint>

#include <array>
#include <string>
#include <vector>

#include <fstream>

#include <Windows.h>
#include <WinUser.h>

namespace 𒂗𒈨𒅕𒃸 {

inline constexpr std::array<std::uint8_t, 47> ANSIPrintableVirtualKeyCodes{{
    // clang-format off
VK_OEM_3,'1','2','3','4','5','6','7','8','9','0',VK_OEM_MINUS,VK_OEM_PLUS,
            'Q','W','E','R','T','Y','U','I','O','P',VK_OEM_4,VK_OEM_6,VK_OEM_5,
              'A','S','D','F','G','H','J','K','L',VK_OEM_1,VK_OEM_7,
                'Z','X','C','V','B','N','M',VK_OEM_COMMA,VK_OEM_PERIOD,VK_OEM_2,
    // clang-format on
}};

struct Font {
  std::wstring name;
  int size_in_points;
};

Font GetUserLatinFont();
std::vector<Font> GetUserCuneiformFonts();

inline void log(std::wstring_view file, int line, std::wstring const& s) {
  std::wofstream(R"(C:\Users\robin\Desktop\Enmerkar.log)",
                 std::ios_base::app | std::ios_base::out)
      << file << L":" << line << L"]"
      << s << L"\n";

}

#define WIDEN(s) L ## s
#define WIDEN_EXPANSION(s) WIDEN(s)

#define LOG(message) 𒂗𒈨𒅕𒃸::log(WIDEN_EXPANSION(__FILE__), __LINE__, (message))

class LatinLayout {
 public:
  static wchar_t GetCharacter(std::uint8_t virtual_key_code);
  static wchar_t GetShiftedCharacter(std::uint8_t virtual_key_code);
};

}  // namespace 𒂗𒈨𒅕𒃸
