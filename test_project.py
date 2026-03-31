import pygame
from project import check_collision, update_high_score, check_difficulty


def test_check_collision_true():
    player_hitbox = pygame.Rect(100, 100, 50, 50)
    mock_surface = pygame.Surface((50, 50))
    obstacles = [{"x": 105, "y": 105, "img": mock_surface}]
    assert check_collision(player_hitbox, obstacles) == True


def test_check_collision_false():
    player_hitbox = pygame.Rect(100, 100, 50, 50)
    mock_surface = pygame.Surface((50, 50))
    obstacles = [{"x": 200, "y": 200, "img": mock_surface}]
    assert check_collision(player_hitbox, obstacles) == False


def test_check_collision_near_miss():
    player_hitbox = pygame.Rect(100, 100, 50, 50)
    mock_surface = pygame.Surface((50, 50))
    # This is close, but because of .inflate(-20, -20), it shouldn't hit
    obstacles = [{"x": 155, "y": 100, "img": mock_surface}]
    assert check_collision(player_hitbox, obstacles) == False


# 1. We define a "fake" save function that does nothing because our update_high_score func uses a save_high_score func
def mock_save(score):
    pass


def test_update_high_score_new_high(monkeypatch):
    # This prevents the real file from being opened/written
    monkeypatch.setattr("project.save_high_score", mock_save)
    current_score = 200
    high_score = 100
    assert update_high_score(current_score, high_score) == 200


def test_update_high_score_no_change(monkeypatch):
    # This prevents the real file from being opened/written
    monkeypatch.setattr("project.save_high_score", mock_save)
    current_score = 80
    high_score = 100
    assert update_high_score(current_score, high_score) == 100


def test_check_difficulty_less_score():
    score = 300
    assert check_difficulty(score) == (5, 3)


def test_check_difficulty_high_score():
    score = 900
    assert check_difficulty(score) == (9, 5)


def test_check_difficulty_medium_score():
    score = 600
    assert check_difficulty(score) == (7, 4)


def test_check_difficulty_boundaries():
    assert check_difficulty(301) == (7, 4)
