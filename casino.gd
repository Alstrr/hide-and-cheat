extends Node2D

var score = 0

func add_score(amount):
	score += amount
	$ScoreLabel.text = "Очки: " + str(score)
	
func _ready():
	$NextRoundButton.pressed.connect(start_new_round)

func start_new_round():
	get_tree().reload_current_scene()
