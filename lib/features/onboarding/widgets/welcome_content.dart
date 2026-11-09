part of '../onboarding_screen.dart';

class _WelcomeContent extends StatelessWidget {
  const _WelcomeContent();

  @override
  Widget build(BuildContext context) {
    final palette = AppTheme.paletteOf(context);
    final isCompact = MediaQuery.sizeOf(context).height < 720;
    final emblemSize = isCompact ? 104.0 : 140.0;
    final emblemMid = isCompact ? 76.0 : 104.0;
    final emblemCore = isCompact ? 56.0 : 76.0;
    final emblemIcon = isCompact ? 28.0 : 38.0;

    return Column(
      children: [
        SizedBox(height: isCompact ? 4 : 8),
        // Glowing coffee emblem matching reference
        Center(
          child: Container(
            width: emblemSize,
            height: emblemSize,
            decoration: BoxDecoration(
              shape: BoxShape.circle,
              color: palette.brand500.withValues(alpha: 0.08),
              border: Border.all(
                color: palette.brand500.withValues(alpha: 0.2),
              ),
            ),
            child: Center(
              child: Container(
                width: emblemMid,
                height: emblemMid,
                decoration: BoxDecoration(
                  shape: BoxShape.circle,
                  border: Border.all(
                    color: palette.brand500.withValues(alpha: 0.3),
                  ),
                ),
                child: Center(
                  child: Container(
                    width: emblemCore,
                    height: emblemCore,
                    decoration: BoxDecoration(
                      shape: BoxShape.circle,
                      gradient: LinearGradient(
                        colors: [palette.brand500, palette.brand700],
                        begin: Alignment.topLeft,
                        end: Alignment.bottomRight,
                      ),
                      boxShadow: [
                        BoxShadow(
                          color: palette.brand900.withValues(alpha: 0.6),
                          blurRadius: isCompact ? 12 : 20,
                          offset: Offset(0, isCompact ? 4 : 8),
                        ),
                      ],
                    ),
                    child: Icon(
                      Icons.coffee_rounded,
                      size: emblemIcon,
                      color: palette.brand50,
                    ),
                  ),
                ),
              ),
            ),
          ),
        ),
        SizedBox(height: isCompact ? 10 : 18),
        Text.rich(
          TextSpan(
            text: 'Know your\n',
            children: [
              TextSpan(
                text: 'coffee.',
                style: TextStyle(color: palette.brand300),
              ),
            ],
          ),
          textAlign: TextAlign.center,
          style: Theme.of(context).textTheme.displaySmall?.copyWith(
            color: palette.brand50,
            fontWeight: FontWeight.w800,
            letterSpacing: -0.5,
            height: 1.15,
            fontSize: isCompact ? 28 : 34,
          ),
        ),
        SizedBox(height: isCompact ? 6 : 10),
        ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 290),
          child: Text(
            'Track caffeine, see your patterns, and stay in control.',
            textAlign: TextAlign.center,
            style: TextStyle(
              color: palette.textMuted,
              fontSize: isCompact ? 12 : 13,
              height: 1.4,
            ),
          ),
        ),
        SizedBox(height: isCompact ? 14 : 22),
        const _BenefitTile(
          icon: Icons.bolt_rounded,
          title: 'One-tap logging',
          subtitle: 'Add a drink in a second',
        ),
        SizedBox(height: isCompact ? 6 : 10),
        const _BenefitTile(
          icon: Icons.show_chart_rounded,
          title: 'Clear patterns',
          subtitle: 'Daily, weekly and monthly intake',
        ),
        SizedBox(height: isCompact ? 6 : 10),
        const _BenefitTile(
          icon: Icons.nights_stay_outlined,
          title: 'Sleep-safe cutoff',
          subtitle: 'Know when caffeine stops affecting you',
          informational: true,
        ),
        SizedBox(height: isCompact ? 8 : 14),
      ],
    );
  }
}
