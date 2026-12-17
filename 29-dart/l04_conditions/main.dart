void main() {
  var x = 0;
  if (x > 0) {
    print('Positive');
  } else if (x == 0) {
    print('Zero');
  } else {
    print('Negative');
  }
  var age = 20;
  var member = false;
  if (age >= 18 && !member) {
    print('Adult guest');
  }
  if (age < 13 || member) {
    print('Discount');
  } else {
    print('Full price');
  }
}
