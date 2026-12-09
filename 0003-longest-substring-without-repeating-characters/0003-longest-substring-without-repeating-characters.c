int lengthOfLongestSubstring(char* s) {
    int lastSeen[256] = {0};
    int left = 0;
    int maxLen = 0;

    for (int right = 0; s[right] != '\0'; right++) {
        unsigned char ch = (unsigned char)s[right];

        if (lastSeen[ch] > left) {
            left = lastSeen[ch];
        }

        lastSeen[ch] = right + 1;
        int currentLen = right - left + 1;
        if (currentLen > maxLen) {
            maxLen = currentLen;
        }
    }

    return maxLen;
}