// document.getElementById("language").addEventListener("change", function () {
//     const selected = this.value;

//     fetch("/select/", {
//       method: "POST",
//       headers: {
//         "Content-Type": "application/json",
//         "X-CSRFToken": "{{ csrf_token }}"
//       },
//       body: JSON.stringify({ language: selected })
//     })
//     .then(response => response.json())
//     .then(data => {
//       document.getElementById("response").innerText = "Ответ: " + data.message;
//     });
//   });