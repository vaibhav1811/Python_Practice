let globalvariable =  "global";

greet();

function greet() {
    
    let functionvariable = "function";

    if(true){
        let blockvariable = "block";
        console.log(globalvariable);    
        console.log(functionvariable);
        console.log(blockvariable);
        variable = 10;
    }
    console.log(variable);
    console.log(typeof variable);
    
    // console.log(blockvariable);
    console.log(functionvariable);
}
console.log(globalvariable);
// console.log(functionvariable);
