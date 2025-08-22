import pygame
import sys

# --- 各コンポーネントの動作メモ ---
# paddle: プレイヤーが左右キーで操作するバー。ボールを跳ね返す。
# ball: ブロックやパドル、壁に当たると跳ね返る。下に落ちるとゲームオーバー。
# blocks: ボールが当たると消滅し、得点が加算される。
# score: 右上に表示。ブロックを壊すごとに10点加算。
# スタートボタン: ゲーム開始前に画面中央に表示。クリックでゲーム開始。
# ゲームオーバー: ボールが下に落ちると表示。Rキーでリスタート可能。

# 初期化
pygame.init()

# 画面サイズ
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("ブロック崩し")

# 色の定義
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)

# フレームレート
clock = pygame.time.Clock()
FPS = 60

# パドルの設定
PADDLE_WIDTH, PADDLE_HEIGHT = 100, 10
paddle = pygame.Rect(WIDTH // 2 - PADDLE_WIDTH // 2, HEIGHT - 30, PADDLE_WIDTH, PADDLE_HEIGHT)
paddle_speed = 7

# ボールの設定
BALL_RADIUS = 8
ball = pygame.Rect(WIDTH // 2, HEIGHT // 2, BALL_RADIUS * 2, BALL_RADIUS * 2)
ball_speed = [4, -4]

# ブロックの設定
BLOCK_ROWS, BLOCK_COLS = 5, 10
BLOCK_WIDTH = WIDTH // BLOCK_COLS
BLOCK_HEIGHT = 20
blocks = [pygame.Rect(col * BLOCK_WIDTH, row * BLOCK_HEIGHT, BLOCK_WIDTH, BLOCK_HEIGHT)
		  for row in range(BLOCK_ROWS) for col in range(BLOCK_COLS)]

# 得点
score = 0

# ゲーム状態
game_active = False
game_over = False

# フォント
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 72)

# スタートボタン
button_rect = pygame.Rect(WIDTH//2-100, HEIGHT//2-40, 200, 80)

def draw_score():
	score_surf = font.render(f"Score: {score}", True, WHITE)
	screen.blit(score_surf, (WIDTH-180, 10))

def draw_start_button():
	pygame.draw.rect(screen, GREEN, button_rect)
	text = font.render("START", True, BLACK)
	screen.blit(text, (button_rect.x+50, button_rect.y+20))

def draw_game_over():
	over_surf = big_font.render("GAME OVER", True, RED)
	screen.blit(over_surf, (WIDTH//2-180, HEIGHT//2-50))

while True:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			pygame.quit()
			sys.exit()
		if not game_active and not game_over:
			if event.type == pygame.MOUSEBUTTONDOWN:
				if button_rect.collidepoint(event.pos):
					game_active = True
		if game_over:
			if event.type == pygame.KEYDOWN:
				if event.key == pygame.K_r:
					# リセット
					paddle = pygame.Rect(WIDTH // 2 - PADDLE_WIDTH // 2, HEIGHT - 30, PADDLE_WIDTH, PADDLE_HEIGHT)
					ball = pygame.Rect(WIDTH // 2, HEIGHT // 2, BALL_RADIUS * 2, BALL_RADIUS * 2)
					ball_speed = [4, -4]
					blocks = [pygame.Rect(col * BLOCK_WIDTH, row * BLOCK_HEIGHT, BLOCK_WIDTH, BLOCK_HEIGHT)
							  for row in range(BLOCK_ROWS) for col in range(BLOCK_COLS)]
					score = 0
					game_active = False
					game_over = False

	screen.fill(BLACK)

	if not game_active and not game_over:
		draw_start_button()
		pygame.display.flip()
		clock.tick(FPS)
		continue

	if game_active:
		# パドルの移動
		keys = pygame.key.get_pressed()
		if keys[pygame.K_LEFT] and paddle.left > 0:
			paddle.move_ip(-paddle_speed, 0)
		if keys[pygame.K_RIGHT] and paddle.right < WIDTH:
			paddle.move_ip(paddle_speed, 0)

		# ボールの移動
		ball.move_ip(ball_speed)

		# 壁との衝突
		if ball.left <= 0 or ball.right >= WIDTH:
			ball_speed[0] = -ball_speed[0]
		if ball.top <= 0:
			ball_speed[1] = -ball_speed[1]

		# パドルとの衝突
		if ball.colliderect(paddle):
			ball_speed[1] = -ball_speed[1]

		# ブロックとの衝突
		for block in blocks[:]:
			if ball.colliderect(block):
				blocks.remove(block)
				ball_speed[1] = -ball_speed[1]
				score += 10
				break

		# ボールが下に落ちた場合
		if ball.bottom >= HEIGHT:
			game_active = False
			game_over = True

		# 描画
		pygame.draw.rect(screen, BLUE, paddle)
		pygame.draw.ellipse(screen, WHITE, ball)
		for block in blocks:
			pygame.draw.rect(screen, RED, block)
		draw_score()

	if game_over:
		draw_game_over()
		info_surf = font.render("Press R to Restart", True, WHITE)
		screen.blit(info_surf, (WIDTH//2-120, HEIGHT//2+40))

	pygame.display.flip()
	clock.tick(FPS)
