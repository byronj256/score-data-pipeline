// Songs page only has a single table
// Page is always formatted the same way

var table = document.querySelector("table");
var rows = table.querySelectorAll("tr");

var data = [];

data.push("player_id,clear_ability");

for (var i = 1; i < rows.length; i++) {
    var cells = rows[i].querySelectorAll("td");
    var ability = cells[3].innerText;
    
    if (!ability) break; // no use for players without ability score
    
    var row = [
        cells[2].innerText,
        ability.substring(1)
    ].join(",");
    
    data.push(row);
}

var csv = data.join("\n");

var blob = new Blob([csv], { type: "text/csv;charset=utf-8;" });
var url = URL.createObjectURL(blob);

var a = document.createElement("a");
a.href = url;
a.download = "players.csv";
a.click();

URL.revokeObjectURL(url);