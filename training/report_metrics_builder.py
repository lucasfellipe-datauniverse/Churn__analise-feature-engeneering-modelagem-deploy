#%%
import pandas as pd
from sklearn import metrics

#%%
def report_metrics(ytrain_true, ytrain_pred_prob, 
                   ytest_true, ytest_pred_prob, 
                   yoot_true, yoot_pred_prob,
                   threshold=0.5):
    # gera um relatorio com metricas de qualidade prontas para logar no mlflow ou salvar onde desejar
    ytrain_pred = (ytrain_pred_prob >= threshold).astype(int)
    ytest_pred = (ytest_pred_prob >= threshold).astype(int)
    yoot_pred = (yoot_pred_prob >= threshold).astype(int)

    report = {'precision_train': round(metrics.precision_score(ytrain_true, ytrain_pred), 3),
              'precision_test': round(metrics.precision_score(ytest_true, ytest_pred), 3),
              'precision_oot': round(metrics.precision_score(yoot_true, yoot_pred), 3), #
              
              'recall_train': round(metrics.recall_score(ytrain_true, ytrain_pred), 3),
              'recall_test': round(metrics.recall_score(ytest_true, ytest_pred), 3),
              'recall_oot': round(metrics.recall_score(yoot_true, yoot_pred), 3),

              'f1_train': round(metrics.f1_score(ytrain_true, ytrain_pred), 3),
              'f1_test': round(metrics.f1_score(ytest_true, ytest_pred), 3),
              'f1_oot': round(metrics.f1_score(yoot_true, yoot_pred), 3),
              
              'roc_auc_train': round(metrics.roc_auc_score(ytrain_true, ytrain_pred_prob), 3),
              'roc_auc_test': round(metrics.roc_auc_score(ytest_true, ytest_pred_prob), 3),
              'roc_auc_oot': round(metrics.roc_auc_score(yoot_true, yoot_pred_prob), 3),

              'pr_auc_train': round(metrics.average_precision_score(ytrain_true, ytrain_pred_prob), 3),
              'pr_auc_test': round(metrics.average_precision_score(ytest_true, ytest_pred_prob), 3),
              'pr_auc_oot': round(metrics.average_precision_score(yoot_true, yoot_pred_prob), 3)
              }
    
    return report