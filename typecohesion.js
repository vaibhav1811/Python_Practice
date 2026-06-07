let string = "42";
let number = 42;
let boolean = true;
let nullValue = null;

// type coercion examples
console.log(string + number); // "4242" (string concatenation)
console.log(number + boolean); // 43 (boolean is coerced to 1)
console.log(number == string); // true (string is coerced to number)
console.log(boolean == 1); // true (boolean is coerced to number)
