# Cost Optimization Playbook

## Cost Categories

| Category | Examples | Tracking |
|----------|----------|----------|
| AI Model Costs | Claude, GPT, Gemini API calls | Per-call in constitution |
| Cloud Infra | EC2, RDS, S3, Lambda | CLI cost scan |
| SaaS Tools | Vercel, GitHub, Sentry | Monthly invoice |
| Dev Tools | IDE subscriptions | Fixed budget |

## Tactics (ordered by impact)

1. **Free tiers first**: Vercel, Supabase, Neon, Cloudflare Workers
2. **Serverless over servers**: Pay per request, not per hour
3. **Spot instances for CI/CD**: 60-90% savings
4. **ARM instances**: t4g vs t3 = 20% cheaper
5. **Auto-shutdown non-prod**: 30-min idle timeout = 75% savings
6. **Cache AI responses**: TTL-based cache for identical prompts
7. **Right-size databases**: Start micro, scale on p95 latency
8. **CDN everything static**: Cloudflare free tier

## Budget Alert Protocol

| Threshold | Action |
|-----------|--------|
| 50% | Yellow warning. Log in constitution. |
| 80% | Orange alert. Review remaining tasks for necessity. |
| 95% | Red alert. Only critical tasks proceed. Background paused. |
| 100% | **HARD STOP**. No cloud operations until next day or limit increase. |

## Resource Lifecycle

1. **Create**: Tag with project, owner, cost-center, auto-terminate, purpose
2. **Monitor**: Track in constitution.cost_optimization.active_resources
3. **Alert**: Idle detection alarm (CPU < 5% for 30min)
4. **Clean**: Auto-terminate on idle or failure
5. **Audit**: Daily scan via cdapos-cost-scan.py

## Unit Economics (track these)

- Cost per API call
- Cost per user
- Cost per deployment
- Cost per feature delivered
