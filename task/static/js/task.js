

document.addEventListener('DOMContentLoaded', function(){
    if ( window.history.replaceState ) {
        window.history.replaceState( null, null, window.location.href );
    }
    console.log("in use");
    var titlefeild = document.getElementById("titlefeild");
    var title = document.getElementById("title");
    var printBtn = document.getElementById("printBtn");
    var table = document.getElementById("mainTable");



    titlefeild.addEventListener("input", function(event) {
        // console.log('Input value changed:', event.target.value);
        title.textContent = "Title | Character left: " + String(20 - event.target.value.length)
        if(20 - event.target.value.length < 0){
            printBtn.disabled = true
        }
        else{
            printBtn.disabled = false
        }
        
        
    });
    // console.log('input value length: ', title.value undefined);
    if (title.value === undefined){
        // console.log('input value length: ', title.value.length);
        printBtn.disabled = true
    }

    // fetch("http://10.0.0.73:5000/api/gettasklog")
    // .then(x => x.text())
    // .then(y => myDisplay(y));

    // <tr>
    //     <tr>
    //         <td>Task</td>
    //     </tr>
    //     <tr>
    //         <td>Description</td>
    //     </tr>
    //     <tr>
    //         <td>Assigned</td>
    //     </tr>
    //     <tr>
    //         <td>ID</td>
    //     </tr>
    // </tr>

    try{
        getText("http://10.0.0.73:5000/api/gettasklog").then((result) => {
            // console.log(result.reverse())
            // resultList = []
            // for (const key in result) {
            //     resultList.push(result[key]);
            // }
            // console.log(resultList)
            if (result.length === 0){
                table.innerHTML = "<tr><td>No data to display its a new day be the first</td></tr>"
            }
            else{


            for (const key in result.reverse()) {
                // console.log(`${key}: `);

                // var newRow = table.insertRow(key);
                // var count = 0;
                var rawString = `
                        <tr>
                            <td>${result[key]["subject"]}</td>
                            <td>${result[key]["description"]}</td>
                            <td>${result[key]["assigned"]}</td>
                            <td>${result[key]["id"]}</td>
                        </tr>`;
                table.innerHTML += rawString;
                // for(const subKey in result[key]) {
                //     // var cellRow = newRow.insertRow(count);
                //     newRow.innerHTML += `<tr><td>${subKey}: ${result[key][subKey]}</td></tr>`;
                //     // console.log();
                //     // count+=1;
                // }
            }
        }

        }).catch((error) => {
            console.error('An error occurred:', error);
        });
        // console.log(data)
        
        // var jdata = JSON.parse(data)
        // jdata.forEach(item => {
        //     console.log(item.name); // Output: Alice, then Bob
        // });
    }
    catch(error){
        console.log(error)
    }

});



async function getText(file) {
  let log = await fetch(file);
  return log.json();
}
//   let y = await x.text();
//   myDisplay(y);


// titlefeild.addEventListener("input", function(event) {
//     // This function will be executed every time the input value changes
//     console.log('Input value changed:', event.target.value);
// });

