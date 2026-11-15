
foreach ($file in @("DerivedGeneralCategory.txt",
                    "DerivedName.txt",
                    "DerivedNumericValues.txt")) {
  Invoke-Webrequest https://www.unicode.org/Public/latest/ucd/extracted/$file `
      -OutFile extracted\$file
}

foreach ($file in @("NameAliases.txt")) {
  Invoke-Webrequest https://www.unicode.org/Public/latest/ucd/$file `
      -OutFile $file
}