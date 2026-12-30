const button = document.getElementById("stopButton")
const paragraph = document.getElementById("returnedValue")

button.addEventListener("click", (event) => {
    paragraph.textContent = "loading stops..."
    navigator.geolocation.getCurrentPosition(showPos, error, {timeout: 10000});
});

async function showPos(position) {
    const lat =  position.coords.latitude;
    const lon = position.coords.longitude;
    paragraph.textContent = "";

    try {
        const response = await fetch("/stops/nearby?lat=" + lat + "&lon=" + lon);

        if (!response.ok) {
            throw new Error(`HTTP error! Status: ${response.status}`);
        }

        const data = await response.json();
        
        const list = document.getElementById("someThing");
        list.textContent = "";


        for (const stops of data) {
            const li = document.createElement("li");
            li.textContent = stops.name + " - " + Math.round(stops.distance) + " meters away";
            list.appendChild(li);
        }

    } catch (error) {
        console.error("Fetch failed with: ", error.message);
        paragraph.textContent = "Fetch failed with: " + error.message;
    }
    
}

function error(code) {
    if (code.code == 1) {paragraph.textContent = "ERROR CODE: " + code.code + " DENIED: PLEASE ALLOW LOCATION SERVICES";}
    if (code.code == 2) {paragraph.textContent = "ERROR CODE: " + code.code + " UNAVAILABLE: SOMETHING WENT WRONG. TRY AGAIN LATER?";}
    if (code.code == 3) {paragraph.textContent = "ERROR CODE: " + code.code + " TIMED OUT: I THINK IT'S PRETTY OBVIOUS WHAT HAPPENED...";}
}