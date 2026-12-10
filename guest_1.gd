extends Button

func _ready():
	is_cheater = randf() < 0.5
	pressed.connect(check_guest)
	await get_tree().create_timer(2.0).timeout
	if is_cheater and not disabled:
		text = "Прячет карту!"

func check_guest():
	if is_cheater:
		text = "Шулер!"
		get_parent().add_score(100)
	else:
		text = "Играет честно"
		get_parent().add_score(-50)
	disabled = true

var is_cheater = 0
