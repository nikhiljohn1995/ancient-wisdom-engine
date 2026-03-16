from .services.post_generator import PostGenerator
from .services.image_renderer import ImageRenderer
from .services.instagram_publisher import InstagramPublisher
from .repository import PostRepository

class Orchestrator:

    def __init__(self):

        self.generator = PostGenerator()
        self.renderer = ImageRenderer()
        self.publisher = InstagramPublisher()
        self.repo = PostRepository()

    def create_and_publish(self, prompt):

        text = self.generator.generate(prompt)

        image_path = self.renderer.render(text)

        post_id = self.repo.save(prompt, text, image_path)

        result = self.publisher.publish(image_path, text)

        return {
            "post_id": post_id,
            "text": text,
            "publish_result": result
        }