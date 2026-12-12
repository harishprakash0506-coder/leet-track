/*
 * Problem: 1448 - Maximum 69 Number
 * Difficulty: Easy
 * URL: https://leetcode.com/problems/maximum-69-number/
 * 
 * Description:
 * You are given a positive integer num consisting only of digits 6 and 9.
 * 
 * Return the maximum number you can get by changing at most one digit (6 becomes 9, and 9 becomes 6).
 * 
 *  
 * Example 1:
 * 
 * Input: num = 9669
 * Output: 9969
 * Explanation: 
 * Changing the first digit results in 6669.
 * Changing the second digit results in 9969.
 * Changing the third digit results in 9699.
 * Changing the fourth digit results in 9666.
 * The maximum number is 9969.
 * 
 * 
 * Example 2:
 * 
 * Input: num = 9996
 * Output: 9999
 * Explanation: Changing the last digit 6 to 9 results in the maximum number.
 * 
 * 
 * Example 3:
 * 
 * Input: num = 9999
 * Output: 9999
 * Explanation: It is better not to apply any change.
 * 
 * 
 *  
 * Constraints:
 * 
 * 
 * 	1 <= num <= 104
 * 	num consists of only 6 and 9 digits.
 * 
 * Sample Test Case:
 *   9669
 */

class Solution {
    public int maximum69Number(int num) {

        int d = (int)(Math.log10(num)) + 1;
        int[] arr = new int[d];
        int k = 0;

        // Extract digits
        while (num > 0) {
            arr[k] = num % 10;
            num /= 10;
            k++;
        }

        // Reverse the array
        for (int i = 0; i < d / 2; i++) {
            int temp = arr[i];
            arr[i] = arr[d - 1 - i];
            arr[d - 1 - i] = temp;
        }

        // Change first 6 to 9
        int count = 0;

        for (int i = 0; i < arr.length; i++) {
            if (count == 0) {
                if (arr[i] == 6) {
                    arr[i] = 9;
                    count++;
                }
            }
        }

        // Convert array into number
        int n = 0;

        for (int i = 0; i < arr.length; i++) {
            n = n * 10 + arr[i];
        }

        return n;
    }
}