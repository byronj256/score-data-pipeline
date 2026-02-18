// Songs page only has a single table
// Page is always formatted the same way

var table = document.querySelector("table");
var rows = table.querySelectorAll("tr");

var data = [];

data.push("song_id,title,level,ec_diff,hc_diff");

for (var i = 1; i < rows.length; i++) {
    var cells = rows[i].querySelectorAll("td");
    
    var link = cells[1].querySelector("a");
    var href = link.getAttribute("href");
    var song_id = href.split("/").filter(Boolean).pop();
    
    //Escape double-quote with double-double-quote
    var song_name = cells[1].innerText.replace(/"/g,'""');
    var song_name = '"' + song_name + '"';
    
    var row = [
        song_id,
        song_name, 
        cells[0].innerText.substring(1),
        cells[3].innerText.substring(1),
        cells[4].innerText.substring(1)
    ].join(",");
    
    data.push(row);
}

var csv = data.join("\n");

var blob = new Blob([csv], { type: "text/csv;charset=utf-8;" });
var url = URL.createObjectURL(blob);

var a = document.createElement("a");
a.href = url;
a.download = "songs.csv";
a.click();

URL.revokeObjectURL(url);