const a = [1,2,3,4,5];

let c = a.find((num) => num % 2 === 0 );
console.log(c);

let d = a.filter((num) => num % 2 === 0 );
console.log(d);

let e = a.slice(2,5);
console.log(e);