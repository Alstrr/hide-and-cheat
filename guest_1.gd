extends Button

func _ready():
	is_cheater = randf() < 0.5
	pressed.connect(check_guest)
	await get_tree().create_timer(2.0).timeout

	var suspicion_chance = 0.2
	if is_cheater:
		suspicion_chance = 0.8

	if randf() < suspicion_chance and not disabled:
		text = "Возится с рукавом..."

func check_guest():
	if is_cheater:
		text = "Шулер!"
		add_theme_color_override("font_disabled_color", Color("#72D6A0"))
		get_parent().add_score(100)
	else:
		text = "Играет честно"
		add_theme_color_override("font_disabled_color", Color("#EF8791"))
		get_parent().add_score(-150)
	disabled = true

var is_cheater = 0
