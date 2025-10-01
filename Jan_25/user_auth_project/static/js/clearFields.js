


const txtmusic = new Audio("https://www.soundjay.com/buttons/sounds/button-20.mp3");

document.getElementById('clear').addEventListener("click", function () {
    document.getElementById('fullname').value = "";
    document.getElementById('email').value="";
    document.getElementById('gender').selectedIndex = 0;
    document.getElementById('course').selectedIndex = 0;
    document.getElementById('mob').value = "";
    document.getElementById('add').value = "";
    document.getElementById('dob').value = "";
    document.getElementById('formFile').value = "";
    txtmusic.play()
});

document.getElementById('regi').addEventListener("click", function() {
    txtmusic.play()
})


document.getElementById('fullname').addEventListener("click", function() {
    txtmusic.play()
})


function loadCursor()
{
    document.getElementById('fullname').focus();
}





