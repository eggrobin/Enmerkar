import Foundation

let subscriptZero: Unicode.Scalar = "₀"
let zero: Unicode.Scalar = "0"
let vowels = CharacterSet(charactersIn: "aeui")
let alphabet = CharacterSet(charactersIn: "abdegŋḫijklmnpqrsṣšśtṭuwzʾ")
let alphabeticalOrder = Dictionary<Unicode.Scalar, Int>.init(
    uniqueKeysWithValues:
        "abdegŋḫijklmnpqrsṣšśtṭuwzʾ".unicodeScalars.enumerated().map(
            { i, c in (c, i) }))

let transliterationLetters = CharacterSet(charactersIn: "abdegŋḫijklmnpqrsṣšśtṭuwzABDEGŊḪIJKLMNPQRSṢŠŚTṬUWZ")
let subscriptables = CharacterSet(charactersIn: "0123456789x")
let subscripts = CharacterSet(charactersIn: "₀₁₂₃₄₅₆₇₈₉ₓ")

func toSubscript(_ c : UnicodeScalar) -> UnicodeScalar {
    return c == "x" ? "ₓ" : UnicodeScalar(subscriptZero.value + (c.value - zero.value))!
}

func fromSubscript(_ c : UnicodeScalar) -> UnicodeScalar {
    return c == "ₓ" ? "x" : UnicodeScalar(zero.value + (c.value - subscriptZero.value))!
}
