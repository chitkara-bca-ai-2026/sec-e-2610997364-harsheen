document.querySelector('#note').onsubmit = function (event) {
  event.preventDefault();
  const note = new FormData(this);
  document.querySelector('#preview').textContent = note.get('subject') + '\n' +
    note.get('sender') + ' <' + note.get('email') + '>\n\n' + note.get('message');
};
