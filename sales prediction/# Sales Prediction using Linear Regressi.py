document.addEventListener("DOMContentLoaded", function () {

    const tvInput = document.getElementById("tv");
    const tvSlider = document.getElementById("tvSlider");
    const radioInput = document.getElementById("radio");
    const radioSlider = document.getElementById("radioSlider");
    const newspaperInput = document.getElementById("newspaper");
    const newspaperSlider = document.getElementById("newspaperSlider");

    if(tvSlider && tvInput){
        tvSlider.addEventListener("input", () => tvInput.value = tvSlider.value);
        tvInput.addEventListener("input", () => tvSlider.value = tvInput.value);
    }

    if(radioSlider && radioInput){
        radioSlider.addEventListener("input", () => radioInput.value = radioSlider.value);
        radioInput.addEventListener("input", () => radioSlider.value = radioInput.value);
    }

    if(newspaperSlider && newspaperInput){
        newspaperSlider.addEventListener("input", () => newspaperInput.value = newspaperSlider.value);
        newspaperInput.addEventListener("input", () => newspaperSlider.value = newspaperInput.value);
    }

    const form = document.getElementById("predictionForm");

    if(form){
        form.addEventListener("submit", function(e){
            e.preventDefault();

            const tv = parseFloat(tvInput.value);
            const radio = parseFloat(radioInput.value);
            const newspaper = parseFloat(newspaperInput.value);

            const predictedSales = predictSales(tv, radio, newspaper);
            const budgetTotal = tv + radio + newspaper;

            const impacts = calculateImpacts(tv, radio, newspaper);

            document.getElementById("predictedAmount").textContent =
                "$" + predictedSales.toFixed(2);

            document.getElementById("budgetTotal").textContent =
                "$" + budgetTotal.toFixed(2);

            document.getElementById("tvImpact").style.width = impacts.tv + "%";
            document.getElementById("radioImpact").style.width = impacts.radio + "%";
            document.getElementById("newspaperImpact").style.width = impacts.newspaper + "%";
        });
    }

});