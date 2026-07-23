document.addEventListener("DOMContentLoaded", () => {

    loadJobDescriptions();

});


// ================================
// Load Job Descriptions
// ================================

async function loadJobDescriptions() {

    try {

        const response = await fetch("/api/job-descriptions");

        const jds = await response.json();

        const select = document.getElementById("jdSelect");

        select.innerHTML =
            '<option value="">Select Job Description</option>';

        jds.forEach(jd => {

            const option = document.createElement("option");

            option.value = jd.JDID;

            option.textContent = jd.FileName;

            select.appendChild(option);

        });

    }

    catch (err) {

        console.error(err);

    }

}


// ================================
// Rank Candidates
// ================================

async function rankCandidates() {

    const jdId = document.getElementById("jdSelect").value;

    if (!jdId) {

        alert("Please select a Job Description.");

        return;

    }

    try {

        const response = await fetch(

            `/api/rank-candidates/${jdId}`

        );

        const candidates = await response.json();

        displayCandidates(candidates);

    }

    catch (err) {

        console.error(err);

    }

}


// ================================
// Display Candidate Cards
// ================================

function displayCandidates(candidates) {

    const container = document.getElementById("candidatesList");

    container.innerHTML = "";

    if (candidates.length === 0) {

        container.innerHTML = "<p>No candidates found.</p>";

        return;

    }

    candidates.forEach((candidate, index) => {

        let medal = "";

        if (index === 0) medal = "🥇";
        else if (index === 1) medal = "🥈";
        else if (index === 2) medal = "🥉";

        const matchedSkills =

            (candidate.MatchedSkills || [])

            .map(skill => `<span class="tag">${skill}</span>`)

            .join("");

        const missingSkills =

            (candidate.MissingSkills || [])

            .map(skill => `<span class="tag missing">${skill}</span>`)

            .join("");

        container.innerHTML += `

            <div class="candidate-card">

                <div class="candidate-header">

                    <h3>${medal} ${candidate.FullName}</h3>

                    <div class="match-score">

                        ${candidate.MatchScore}%

                    </div>

                </div>

                <p><strong>Email:</strong> ${candidate.EmailID || "-"}</p>

                <p><strong>Phone:</strong> ${candidate.Phone || "-"}</p>

                <p><strong>Experience:</strong> ${candidate.Experience || "-"}</p>

                <p><strong>Education:</strong> ${candidate.HighestEducation || "-"}</p>

                <br>

                <strong>Matched Skills</strong>

                <div class="skills-tags">

                    ${matchedSkills}

                </div>

                <br>

                <strong>Missing Skills</strong>

                <div class="skills-tags">

                    ${missingSkills}

                </div>

            </div>

            <br>

        `;

    });

}


// ================================
// Search Candidates
// ================================

function performSearch() {

    const search =

        document

        .getElementById("searchInput")

        .value

        .toLowerCase();

    const cards =

        document.querySelectorAll(".candidate-card");

    cards.forEach(card => {

        const text =

            card.textContent.toLowerCase();

        if (text.includes(search))

            card.style.display = "block";

        else

            card.style.display = "none";

    });

}


// ================================
// Clear Search
// ================================

function clearSearch() {

    document.getElementById("searchInput").value = "";

    performSearch();

}