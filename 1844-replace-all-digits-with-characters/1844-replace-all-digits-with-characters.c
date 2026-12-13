char* replaceDigits(char* s) {
    int n = strlen(s);
    for (int i = 0; i + 1 < n; i += 2) {
        s[i + 1] = (char)(s[i] + (s[i + 1] - '0'));
    }
    return s;
}