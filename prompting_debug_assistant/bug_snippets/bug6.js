function calculateAverage(scores) {
    let total = 0;

    for (let i = 0; i < scores.length; i++) {
        total = total + scores[i];
    }

    if (scores.length === 0) {
        throw new Error("Cannot calculate average of an empty array");
    }

    return total / scores.length;
}

function main() {
    const emptyScores = [];
    const avg = calculateAverage(emptyScores);
    console.log("Average:", avg);
}

main();
