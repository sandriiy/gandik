from app.core.services.analysis_service import AnalysisService
from app.core.services.post_service import PostService
from app.core.services.trend_service import TrendService


class GandikWorkflow:
    def __init__(self) -> None:
        self.trend_service = TrendService()
        self.analysis_service = AnalysisService()
        self.post_service = PostService()

    def run(self) -> dict:
        trends = self.trend_service.fetch_trends()
        best_topic = self.analysis_service.pick_best_topic(trends)

        if not best_topic:
            return {
                "status": "skipped",
                "reason": "No suitable topic found",
            }

        post_result = self.post_service.create_and_publish_post(best_topic)

        return {
            "status": "success",
            "topic": best_topic,
            "post_result": post_result,
        }