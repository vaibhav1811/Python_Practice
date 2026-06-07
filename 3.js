function scope()
{
    if(true){
        var count = 10;
        let blockCount = 20;
        console.log(count);
        console.log(blockCount);

    }
     console.log(count);
    //  console.log(blockCount);
}

scope();