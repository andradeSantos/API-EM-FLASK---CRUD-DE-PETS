from flask import Flask, jsonify, request
from bd import pets

app = Flask(__name__)
pet = pets

@app.route("/", methods=["GET"])
def listarPets():
    return jsonify(pet)


@app.route("/", methods=["POST"])
def novoPet():
    novo_pet = request.get_json()
    pet.append(novo_pet)
    return jsonify(pet)


@app.route("/<int:id>",methods=["PUT"])
def editPet(id):
    pet_alterado = request.get_json()
    for index,p in enumerate(pet):
        if p.get("id") == id:
            pet[index].update(pet_alterado)
            return jsonify(pet)


@app.route("/<int:id>", methods=["GET"])
def listarID(id):
    for p in pet:
        if p.get("id") == id:
            return jsonify(p)
    return jsonify({"erro": "Pet não encontrado"}), 404


@app.route("/<int:id>",methods=["DELETE"])
def deletePet(id):
    for index,p in enumerate(pet):
        if p.get("id") == id:
            del pet[index]
            return jsonify(pet)
    


app.run(port=5000,host='localhost',debug=True)