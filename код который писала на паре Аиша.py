let user = {
    firstName: "alex",
    lastName: "Alexsaev",
    age: 23,
    city: "magas"
};
console.log(user);

user.city = "NAZRAN";
user.age = 43;
user.firstName = "AISHA";
user.lastName = "Albogachieva"
console.log(user);



let user2 = {
    firstName: "ivan",
    "lastName": "ivanov",
    age: 32,
    city: "moscow"
}
user2["lastName"] = "magaev"
console.log(user2);


let person = {
    name: "ivan",
    age: 44
}
console.log("city" in person);// in проверяет есть ли ключ в списке 
person.city = "nazran"// создал ключ даже если в списке его не было и присвоил значение


console.log(person.city);// обратившись к несуществующему объекту JS создает ее показывает что там пусто

//Дополнительные методы работы с объектами (delete, сравнение объектов)

const book = {
	title: 'Война и мир',
	author: 'Лев Толстой',
	pages: 1274,
	isFinished: true,
	usersReading: [1946, 1293, 7743]
}

delete book.pages // удаляет ключ
console.log(book);

console.log({} == {});// это ложь потому что сравниваются ссылки к РАЗНЫМ ячейкам, а не их значения.


let a = {name: "aisha"}
let b = {name: "aisha"}
console.log(a == b);// ложь так как ссылки разные 

let c = {name: "aisha"}
let v= c
console.log(c == v);// истина так как мы присвоили "v" сслыку "c". и получается что ссылки у них одинаковые.


let student = {
    name: "aisha",
    lastName: "Albogachieva",
    age: 16,
    group: "2P1-9-24"
};

let car = new Object()


