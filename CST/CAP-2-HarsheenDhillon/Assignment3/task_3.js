const search = document.querySelector('#search');
const products = document.querySelectorAll('article');
const bag = document.querySelector('#bag');
let count = 0;
let total = 0;

function filterProducts() {
  let matches = 0;
  for (const product of products) {
    const text = product.textContent.toLowerCase();
    product.hidden = !text.includes(search.value.trim().toLowerCase());
    if (!product.hidden) matches++;
  }
  document.querySelector('#empty').hidden = matches > 0;
}

search.oninput = filterProducts;
for (const button of document.querySelectorAll('nav button')) {
  button.onclick = function () {
    search.value = button.textContent === 'All' ? '' : button.textContent;
    filterProducts();
  };
}
for (const product of products) {
  product.querySelector('button').onclick = function () {
    total += Number(product.querySelector('p').textContent.slice(1));
    count++;
    bag.textContent = 'In your bag: ' + count + ' · Total ₹' + total;
  };
}
document.querySelector('#clear').onclick = function () {
  count = total = 0;
  bag.textContent = 'Your bag is empty.';
};
