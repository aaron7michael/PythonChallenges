"""
From: https://www.boot.dev/challenges/07655ac0-bc0c-40e4-90b9-7e2015dc5ca8

The build_frequency_report function is supposed to build a frequency report from a string.

Right now it has a few problems:
- it counts spaces
- it treats uppercase and lowercase letters as different characters
- its output format does not match the expected report exactly

Expected behavior:
Given a string, return a single string where:
- spaces are ignored
- letters are counted case-insensitively
- characters stay in the order they were first seen
- each line uses this format: character: count

Original function:
def build_frequency_report(text):
    counts = {}

    for char in text:
        if char not in counts:
            counts[char] = 0
        counts[char] += 1

    report = ""
    for char in counts:
        report += char + ": " + str(counts[char]) + "\n"

    return report
"""
def to_lower(char):
    c_code = ord(char)
    if c_code >= ord("A") and c_code <= ord("Z"):
        return chr(c_code + 32)
    else:
        return char

def build_frequency_report(text):
    counts = {}
    report_chars = []
    for char in text.replace(" ", ""):
        l_char = to_lower(char)
        if l_char not in counts:
            counts[l_char] = 0
            report_chars.append(l_char)
        counts[l_char] += 1

    report = ""
    index = 0
    for char in report_chars:
        report += f'{char}: {str(counts[char])}'
        if index < len(report_chars) - 1:
            report += '\n'
            index += 1

    return report