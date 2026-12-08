# مكتبة treverhines_rbf للغة APL

مكتبة rbf للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rbf`.

## التثبيت

```
عمار مكتبة تحميل treverhines_rbf
```

أو من داخل مشروعك:

```apl
استورد rbf
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rbf`، فلازم تكون متسطبة:

```
pip install treverhines-rbf
```

## الكلمات اللي بتضيفها

**129 عنصراً عربياً** (الدوال: 126، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ربف_باسيس_RBF` | `rbf.basis.RBF` | دالة |
| `ربف_باسيس_RBF_امسح_ذاكرة_مؤقتة` | `rbf.basis.RBF.clear_cache` | دالة |
| `ربف_باسيس_RBF_سينتير_قيمة` | `rbf.basis.RBF.center_value` | دالة |
| `ربف_باسيس_أضف_بريكومبيليد_إلى_ربف_كاتشيس` | `rbf.basis.add_precompiled_to_rbf_caches` | دالة |
| `ربف_باسيس_امسح_ربف_كاتشيس` | `rbf.basis.clear_rbf_caches` | دالة |
| `ربف_باسيس_جلب_ر` | `rbf.basis.get_r` | دالة |
| `ربف_باسيس_جلب_ربف` | `rbf.basis.get_rbf` | دالة |
| `ربف_باسيس_جلب_يبس` | `rbf.basis.get_eps` | دالة |
| `ربف_باسيس_سبارس_RBF` | `rbf.basis.SparseRBF` | دالة |
| `ربف_بد_دومين_اس_دومين` | `rbf.pde.domain.as_domain` | دالة |
| `ربف_بد_دومين_دومين` | `rbf.pde.domain.Domain` | دالة |
| `ربف_بد_دومين_دومين_بويلد_رتري` | `rbf.pde.domain.Domain.build_rtree` | دالة |
| `ربف_بد_دومين_دومين_تقاطع_بوينت` | `rbf.pde.domain.Domain.intersection_point` | دالة |
| `ربف_بد_دومين_دومين_تقاطع_عدد` | `rbf.pde.domain.Domain.intersection_count` | دالة |
| `ربف_بد_دومين_دومين_سناب` | `rbf.pde.domain.Domain.snap` | دالة |
| `ربف_بد_دومين_دومين_ورينت_سيمبليسيس` | `rbf.pde.domain.Domain.orient_simplices` | دالة |
| `ربف_بد_دومين_دومين_يحتوي` | `rbf.pde.domain.Domain.contains` | دالة |
| `ربف_بد_دومين_سفير` | `rbf.pde.domain.sphere` | دالة |
| `ربف_بد_دومين_سكوار` | `rbf.pde.domain.square` | دالة |
| `ربف_بد_دومين_سيركل` | `rbf.pde.domain.circle` | دالة |
| `ربف_بد_دومين_كوب` | `rbf.pde.domain.cube` | دالة |
| `ربف_بد_فد_ويغت_ماتريكس` | `rbf.pde.fd.weight_matrix` | دالة |
| `ربف_بد_فد_ويغتس` | `rbf.pde.fd.weights` | دالة |
| `ربف_بد_نوديس_أدنى_ينيرجي_نوديس` | `rbf.pde.nodes.min_energy_nodes` | دالة |
| `ربف_بد_نوديس_بريبار_نوديس` | `rbf.pde.nodes.prepare_nodes` | دالة |
| `ربف_بد_نوديس_بويسون_ديسك_نوديس` | `rbf.pde.nodes.poisson_disc_nodes` | دالة |
| `ربف_بد_نوديس_ديسبيرس` | `rbf.pde.nodes.disperse` | دالة |
| `ربف_بد_نوديس_نيغبور_ارجسورت` | `rbf.pde.nodes.neighbor_argsort` | دالة |
| `ربف_بد_هالتون_جلوبال_هالتون_تسلسل` | `rbf.pde.halton.GlobalHaltonSequence` | دالة |
| `ربف_بد_هالتون_هالتون_تسلسل` | `rbf.pde.halton.HaltonSequence` | دالة |
| `ربف_بد_هالتون_هالتون_تسلسل_راندينت` | `rbf.pde.halton.HaltonSequence.randint` | دالة |
| `ربف_بد_هالتون_هالتون_تسلسل_عشوائي` | `rbf.pde.halton.HaltonSequence.random` | دالة |
| `ربف_بد_هالتون_هالتون_تسلسل_ونيفورم` | `rbf.pde.halton.HaltonSequence.uniform` | دالة |
| `ربف_بد_يلاستيك_يلاستيك_2_د_بودي_فورك` | `rbf.pde.elastic.elastic2d_body_force` | دالة |
| `ربف_بد_يلاستيك_يلاستيك_2_د_ديسبلاسيمينت` | `rbf.pde.elastic.elastic2d_displacement` | دالة |
| `ربف_بد_يلاستيك_يلاستيك_2_د_سورفاك_فورك` | `rbf.pde.elastic.elastic2d_surface_force` | دالة |
| `ربف_بد_يلاستيك_يلاستيك_3_د_بودي_فورك` | `rbf.pde.elastic.elastic3d_body_force` | دالة |
| `ربف_بد_يلاستيك_يلاستيك_3_د_ديسبلاسيمينت` | `rbf.pde.elastic.elastic3d_displacement` | دالة |
| `ربف_بد_يلاستيك_يلاستيك_3_د_سورفاك_فورك` | `rbf.pde.elastic.elastic3d_surface_force` | دالة |
| `ربف_جاوس_اوتليرس` | `rbf.gauss.outliers` | دالة |
| `ربف_جاوس_جاوسيان_بروسيس` | `rbf.gauss.GaussianProcess` | دالة |
| `ربف_جاوس_جاوسيان_بروسيس_أضف` | `rbf.gauss.GaussianProcess.add` | دالة |
| `ربف_جاوس_جاوسيان_بروسيس_اوتليرس` | `rbf.gauss.GaussianProcess.outliers` | دالة |
| `ربف_جاوس_جاوسيان_بروسيس_باسيس` | `rbf.gauss.GaussianProcess.basis` | دالة |
| `ربف_جاوس_جاوسيان_بروسيس_ديفيرينتيات` | `rbf.gauss.GaussianProcess.differentiate` | دالة |
| `ربف_جاوس_جاوسيان_بروسيس_سكال` | `rbf.gauss.GaussianProcess.scale` | دالة |
| `ربف_جاوس_جاوسيان_بروسيس_سوبتراكت` | `rbf.gauss.GaussianProcess.subtract` | دالة |
| `ربف_جاوس_جاوسيان_بروسيس_شرط` | `rbf.gauss.GaussianProcess.condition` | دالة |
| `ربف_جاوس_جاوسيان_بروسيس_عينة` | `rbf.gauss.GaussianProcess.sample` | دالة |
| `ربف_جاوس_جاوسيان_بروسيس_فاريانك` | `rbf.gauss.GaussianProcess.variance` | دالة |
| `ربف_جاوس_جاوسيان_بروسيس_كوفاريانك` | `rbf.gauss.GaussianProcess.covariance` | دالة |
| `ربف_جاوس_جاوسيان_بروسيس_ليكيليهود` | `rbf.gauss.GaussianProcess.likelihood` | دالة |
| `ربف_جاوس_جاوسيان_بروسيس_متوسط` | `rbf.gauss.GaussianProcess.mean` | دالة |
| `ربف_جاوس_جاوسيان_بروسيس_ميمويز` | `rbf.gauss.GaussianProcess.memoize` | دالة |
| `ربف_جاوس_جاوسيان_بروسيس_مينسد` | `rbf.gauss.GaussianProcess.meansd` | دالة |
| `ربف_جاوس_جاوسيان_بروسيس_هل_بوسيتيف_ديفينيت` | `rbf.gauss.GaussianProcess.is_positive_definite` | دالة |
| `ربف_جاوس_جباسيس` | `rbf.gauss.gpbasis` | دالة |
| `ربف_جاوس_جبجيبس` | `rbf.gauss.gpgibbs` | دالة |
| `ربف_جاوس_جبس` | `rbf.gauss.gpse` | دالة |
| `ربف_جاوس_جبولي` | `rbf.gauss.gppoly` | دالة |
| `ربف_جاوس_جبيسو` | `rbf.gauss.gpiso` | دالة |
| `ربف_جاوس_جبيكسب` | `rbf.gauss.gpexp` | دالة |
| `ربف_جاوس_ديفيرينتياتور` | `rbf.gauss.differentiator` | دالة |
| `ربف_جاوس_زيرو_دينس_كوفاريانك` | `rbf.gauss.zero_dense_covariance` | دالة |
| `ربف_جاوس_زيرو_سبارس_كوفاريانك` | `rbf.gauss.zero_sparse_covariance` | دالة |
| `ربف_جاوس_زيرو_فاريانك` | `rbf.gauss.zero_variance` | دالة |
| `ربف_جاوس_زيرو_متوسط` | `rbf.gauss.zero_mean` | دالة |
| `ربف_جاوس_كوفاريانك_ديفيرينتياتور` | `rbf.gauss.covariance_differentiator` | دالة |
| `ربف_جاوس_ليكيليهود` | `rbf.gauss.likelihood` | دالة |
| `ربف_جاوس_يمبتي_باسيس` | `rbf.gauss.empty_basis` | دالة |
| `ربف_جبروك_اوتليرس` | `rbf.gproc.outliers` | دالة |
| `ربف_جبروك_جاوسيان_بروسيس` | `rbf.gproc.GaussianProcess` | دالة |
| `ربف_جبروك_جاوسيان_بروسيس_أضف` | `rbf.gproc.GaussianProcess.add` | دالة |
| `ربف_جبروك_جاوسيان_بروسيس_اوتليرس` | `rbf.gproc.GaussianProcess.outliers` | دالة |
| `ربف_جبروك_جاوسيان_بروسيس_باسيس` | `rbf.gproc.GaussianProcess.basis` | دالة |
| `ربف_جبروك_جاوسيان_بروسيس_ديفيرينتيات` | `rbf.gproc.GaussianProcess.differentiate` | دالة |
| `ربف_جبروك_جاوسيان_بروسيس_سجل_ليكيليهود` | `rbf.gproc.GaussianProcess.log_likelihood` | دالة |
| `ربف_جبروك_جاوسيان_بروسيس_سكال` | `rbf.gproc.GaussianProcess.scale` | دالة |
| `ربف_جبروك_جاوسيان_بروسيس_سوبتراكت` | `rbf.gproc.GaussianProcess.subtract` | دالة |
| `ربف_جبروك_جاوسيان_بروسيس_شرط` | `rbf.gproc.GaussianProcess.condition` | دالة |
| `ربف_جبروك_جاوسيان_بروسيس_عينة` | `rbf.gproc.GaussianProcess.sample` | دالة |
| `ربف_جبروك_جاوسيان_بروسيس_فاريانك` | `rbf.gproc.GaussianProcess.variance` | دالة |
| `ربف_جبروك_جاوسيان_بروسيس_كوفاريانك` | `rbf.gproc.GaussianProcess.covariance` | دالة |
| `ربف_جبروك_جاوسيان_بروسيس_متوسط` | `rbf.gproc.GaussianProcess.mean` | دالة |
| `ربف_جبروك_جاوسيان_بروسيس_هل_بوسيتيف_ديفينيت` | `rbf.gproc.GaussianProcess.is_positive_definite` | دالة |
| `ربف_جبروك_جبجيبس` | `rbf.gproc.gpgibbs` | دالة |
| `ربف_جبروك_جبولي` | `rbf.gproc.gppoly` | دالة |
| `ربف_جبروك_جبيسو` | `rbf.gproc.gpiso` | دالة |
| `ربف_جبروك_ديفيرينتياتور` | `rbf.gproc.differentiator` | دالة |
| `ربف_جبروك_زيرو_فاريانك` | `rbf.gproc.zero_variance` | دالة |
| `ربف_جبروك_زيرو_كوفاريانك` | `rbf.gproc.zero_covariance` | دالة |
| `ربف_جبروك_زيرو_متوسط` | `rbf.gproc.zero_mean` | دالة |
| `ربف_جبروك_سجل_ليكيليهود` | `rbf.gproc.log_likelihood` | دالة |
| `ربف_جبروك_عينة` | `rbf.gproc.sample` | دالة |
| `ربف_جبروك_كوفاريانك_ديفيرينتياتور` | `rbf.gproc.covariance_differentiator` | دالة |
| `ربف_جبروك_نيف_فاريانك_كونستروكتور` | `rbf.gproc.naive_variance_constructor` | دالة |
| `ربف_جبروك_يمبتي_باسيس` | `rbf.gproc.empty_basis` | دالة |
| `ربف_لينالج_GMRES_سولفير` | `rbf.linalg.GMRESSolver` | دالة |
| `ربف_لينالج_GMRES_سولفير_سولف` | `rbf.linalg.GMRESSolver.solve` | دالة |
| `ربف_لينالج_اس_اري` | `rbf.linalg.as_array` | دالة |
| `ربف_لينالج_اس_سبارس_ور_اري` | `rbf.linalg.as_sparse_or_array` | دالة |
| `ربف_لينالج_بارتيتيونيد_بوس_ديف_سولفير` | `rbf.linalg.PartitionedPosDefSolver` | دالة |
| `ربف_لينالج_بارتيتيونيد_بوس_ديف_سولفير_سولف` | `rbf.linalg.PartitionedPosDefSolver.solve` | دالة |
| `ربف_لينالج_بارتيتيونيد_سولفير` | `rbf.linalg.PartitionedSolver` | دالة |
| `ربف_لينالج_بارتيتيونيد_سولفير_سولف` | `rbf.linalg.PartitionedSolver.solve` | دالة |
| `ربف_لينالج_بوس_ديف_سولفير` | `rbf.linalg.PosDefSolver` | دالة |
| `ربف_لينالج_بوس_ديف_سولفير_L` | `rbf.linalg.PosDefSolver.L` | دالة |
| `ربف_لينالج_بوس_ديف_سولفير_سجل_ديت` | `rbf.linalg.PosDefSolver.log_det` | دالة |
| `ربف_لينالج_بوس_ديف_سولفير_سولف` | `rbf.linalg.PosDefSolver.solve` | دالة |
| `ربف_لينالج_بوس_ديف_سولفير_سولف_L` | `rbf.linalg.PosDefSolver.solve_L` | دالة |
| `ربف_لينالج_سولفير` | `rbf.linalg.Solver` | دالة |
| `ربف_لينالج_سولفير_سولف` | `rbf.linalg.Solver.solve` | دالة |
| `ربف_لينالج_هل_بوسيتيف_ديفينيت` | `rbf.linalg.is_positive_definite` | دالة |
| `ربف_وتيلس_KD_تري` | `rbf.utils.KDTree` | دالة |
| `ربف_وتيلس_KD_تري_كويري` | `rbf.utils.KDTree.query` | دالة |
| `ربف_وتيلس_اسيرت_شاب` | `rbf.utils.assert_shape` | دالة |
| `ربف_وتيلس_امسح_ميمويز_كاتشيس` | `rbf.utils.clear_memoize_caches` | دالة |
| `ربف_وتيلس_جلب_ارج_عدد` | `rbf.utils.get_arg_count` | دالة |
| `ربف_وتيلس_ميمويز` | `rbf.utils.Memoize` | دالة |
| `ربف_وتيلس_ميمويز_اري_ينبوت` | `rbf.utils.MemoizeArrayInput` | دالة |
| `ربف_وتيلس_ميمويز_امسح_ذاكرة_مؤقتة` | `rbf.utils.Memoize.clear_cache` | دالة |
| `ربف_وتيلس_نو_شاب_اسيرتيونس` | `rbf.utils.no_shape_assertions` | دالة |
| `ربف_ينتيربولات_K_نيريست_RBF_ينتيربولانت` | `rbf.interpolate.KNearestRBFInterpolant` | دالة |
| `ربف_ينتيربولات_RBF_ينتيربولانت` | `rbf.interpolate.RBFInterpolant` | دالة |
| `ربف_ينتيربولات_RBF_ينتيربولانت_جمل` | `rbf.interpolate.RBFInterpolant.gml` | دالة |
| `ربف_ينتيربولات_RBF_ينتيربولانت_لوكف` | `rbf.interpolate.RBFInterpolant.loocv` | دالة |
| `ربف_بد_هالتون_جلوبال_هالتون_تسلسل_COUNT` | `rbf.pde.halton.GlobalHaltonSequence.COUNT` | ثابت |
| `ربف_لينالج_HAS_تشولمود` | `rbf.linalg.HAS_CHOLMOD` | ثابت |
| `ربف_لينالج_تشولمود_MSG` | `rbf.linalg.CHOLMOD_MSG` | ثابت |
