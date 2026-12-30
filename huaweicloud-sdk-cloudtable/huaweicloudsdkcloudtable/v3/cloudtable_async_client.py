# coding: utf-8

from __future__ import absolute_import

import importlib
import warnings

from huaweicloudsdkcore.client import Client, ClientBuilder
from huaweicloudsdkcore.utils import http_utils
from huaweicloudsdkcore.sdk_stream_request import SdkStreamRequest

try:
    from huaweicloudsdkcore.invoker.invoker import AsyncInvoker
except ImportError as e:
    warnings.warn(str(e) + ", please check if you are using the same versions of 'huaweicloudsdkcore' and 'huaweicloudsdkcloudtable'")


class CloudTableAsyncClient(Client):
    def __init__(self):
        super().__init__()
        self.model_package = importlib.import_module("huaweicloudsdkcloudtable.v3.model")

    @classmethod
    def new_builder(cls, clazz=None):
        if not clazz:
            client_builder = ClientBuilder(cls)
        else:
            if clazz.__name__ != "CloudTableAsyncClient":
                raise TypeError("client type error, support client type is CloudTableAsyncClient")
            client_builder = ClientBuilder(clazz)

        

        return client_builder

    def add_cluster_disk_async(self, request):
        r"""增加集群磁盘数量

        ### 功能介绍
        
        为指定集群的指定节点类型增加数据盘数量。
        
        ### 接口约束
        
        - disk_num为增加后的磁盘总数，必须大于当前磁盘数，上限为10。
        - 当前仅StarRocks集群支持增加磁盘，且只能指定backend节点。
        - 本接口当前仅支持按需集群。包周期集群、存算分离（计算组）集群的同类操作请通过控制台完成。
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for AddClusterDisk
        :type request: :class:`huaweicloudsdkcloudtable.v3.AddClusterDiskRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.AddClusterDiskResponse`
        """
        http_info = self._add_cluster_disk_http_info(request)
        return self._call_api(**http_info)

    def add_cluster_disk_async_invoker(self, request):
        http_info = self._add_cluster_disk_http_info(request)
        return AsyncInvoker(self, http_info)

    def _add_cluster_disk_http_info(self, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v3/{project_id}/clusters/{cluster_id}/disks",
            "request_type": request.__class__.__name__,
            "response_type": "AddClusterDiskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']

        query_params = []

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def cancel_backup_restore_task_async(self, request):
        r"""取消恢复任务

        ### 功能介绍
        
        取消执行中的备份恢复任务，该接口为异步接口，取消结果请通过[查询恢复任务详情](x-wc://file&#x3D;zh-cn_topic_0000002809920234.html)接口获取。
        
        ### 接口约束
        
        - 仅执行中（RUNNING）的任务可取消。
        - 取消为异步操作，需轮询[查询恢复任务详情](x-wc://file&#x3D;zh-cn_topic_0000002809920234.html)接口确认任务状态变为非RUNNING，在此之前删除关联备份的请求会被拒绝。
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for CancelBackupRestoreTask
        :type request: :class:`huaweicloudsdkcloudtable.v3.CancelBackupRestoreTaskRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.CancelBackupRestoreTaskResponse`
        """
        http_info = self._cancel_backup_restore_task_http_info(request)
        return self._call_api(**http_info)

    def cancel_backup_restore_task_async_invoker(self, request):
        http_info = self._cancel_backup_restore_task_http_info(request)
        return AsyncInvoker(self, http_info)

    def _cancel_backup_restore_task_http_info(self, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v3/{project_id}/clusters/{cluster_id}/backup-restore-tasks/{task_id}/cancel",
            "request_type": request.__class__.__name__,
            "response_type": "CancelBackupRestoreTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_backup_job_async(self, request):
        r"""创建备份任务

        ### 功能介绍
        
        本接口用于创建集群备份任务，支持周期性自动备份与立即执行的一次性备份。
        
        当type为SCHEDULED时，按start_time和interval_days进行周期性备份，并依据retention_count保留最近若干份备份。
        
        当type为ONE_TIME时，提交后立即执行一次备份。
        
        备份粒度可通过database_objects参数灵活指定，不传表示集群级备份，仅列库表示库级备份，带表清单则表示表级备份。
        
        ### 接口约束
        
        - 备份与恢复能力当前仅StarRocks集群支持。
        - 集群内不存在任何数据库或表时无法创建备份。
        - type为SCHEDULED时，start_time、interval_days、retention_count必填，且interval_days必须大于0。
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for CreateBackupJob
        :type request: :class:`huaweicloudsdkcloudtable.v3.CreateBackupJobRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.CreateBackupJobResponse`
        """
        http_info = self._create_backup_job_http_info(request)
        return self._call_api(**http_info)

    def create_backup_job_async_invoker(self, request):
        http_info = self._create_backup_job_http_info(request)
        return AsyncInvoker(self, http_info)

    def _create_backup_job_http_info(self, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v3/{project_id}/clusters/{cluster_id}/backup-jobs",
            "request_type": request.__class__.__name__,
            "response_type": "CreateBackupJobResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']

        query_params = []

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_cluster_async(self, request):
        r"""创建集群

        ### 功能介绍
        
        创建一个CloudTable集群。本接口为异步接口，接口返回集群ID与任务ID，可调用[查询任务状态](x-wc://file&#x3D;zh-cn_topic_0000002809760214.html)接口跟踪创建进度。
        
        ### 接口约束
        
        - 本接口创建的是按需计费集群；包周期集群与存算分离（计算组）集群请通过控制台创建。
        - 集群名称创建后不可修改，且会作为节点主机名使用，不允许包含下划线。
        - 各引擎可选的节点类型、节点数量上下限、磁盘类型与容量范围，请先调用[查询规格列表](x-wc://file&#x3D;zh-cn_topic_0000002837920165.html)接口获取，越界时创建失败。
        - 单次请求只创建一个集群，同一账号可创建的集群数量受配额限制。
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for CreateCluster
        :type request: :class:`huaweicloudsdkcloudtable.v3.CreateClusterRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.CreateClusterResponse`
        """
        http_info = self._create_cluster_http_info(request)
        return self._call_api(**http_info)

    def create_cluster_async_invoker(self, request):
        http_info = self._create_cluster_http_info(request)
        return AsyncInvoker(self, http_info)

    def _create_cluster_http_info(self, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v3/{project_id}/clusters",
            "request_type": request.__class__.__name__,
            "response_type": "CreateClusterResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_backup_async(self, request):
        r"""删除备份

        ### 功能介绍
        
        删除指定备份，删除后备份数据不可恢复。
        
        ### 接口约束
        
        - 备份自身处于备份中状态时不允许删除。
        - 备份被进行中的恢复任务引用时不允许删除，请等待恢复任务结束后重试；可先调用[查询恢复任务列表](x-wc://file&#x3D;zh-cn_topic_0000002838000159.html)接口确认该备份没有执行中的恢复任务。
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for DeleteBackup
        :type request: :class:`huaweicloudsdkcloudtable.v3.DeleteBackupRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.DeleteBackupResponse`
        """
        http_info = self._delete_backup_http_info(request)
        return self._call_api(**http_info)

    def delete_backup_async_invoker(self, request):
        http_info = self._delete_backup_http_info(request)
        return AsyncInvoker(self, http_info)

    def _delete_backup_http_info(self, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v3/{project_id}/clusters/{cluster_id}/backups/{backup_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteBackupResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']
        if 'backup_id' in local_var_params:
            path_params['backup_id'] = local_var_params['backup_id']

        query_params = []

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_backup_job_async(self, request):
        r"""删除备份任务

        ### 功能介绍
        
        删除指定的备份任务。删除后该任务不再产生新的备份；已产生的备份可随请求一并删除。
        
        ### 接口约束
        
        is_delete_backups为true时，同时删除该任务已产生的备份，备份删除后不可恢复。is_delete_backups为false时，仅删除任务配置，保留已有备份。
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for DeleteBackupJob
        :type request: :class:`huaweicloudsdkcloudtable.v3.DeleteBackupJobRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.DeleteBackupJobResponse`
        """
        http_info = self._delete_backup_job_http_info(request)
        return self._call_api(**http_info)

    def delete_backup_job_async_invoker(self, request):
        http_info = self._delete_backup_job_http_info(request)
        return AsyncInvoker(self, http_info)

    def _delete_backup_job_http_info(self, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v3/{project_id}/clusters/{cluster_id}/backup-jobs/{job_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteBackupJobResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']
        if 'job_id' in local_var_params:
            path_params['job_id'] = local_var_params['job_id']

        query_params = []
        if 'is_delete_backups' in local_var_params:
            query_params.append(('is_delete_backups', local_var_params['is_delete_backups']))

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_cluster_async(self, request):
        r"""删除集群

        ### 功能介绍
        
        删除指定集群并释放其节点与存储资源，删除后集群内数据不可恢复。
        
        ### 接口约束
        
        存在进行中的变更或备份、恢复任务时请求会被拒绝，需等待任务结束后重试。
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for DeleteCluster
        :type request: :class:`huaweicloudsdkcloudtable.v3.DeleteClusterRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.DeleteClusterResponse`
        """
        http_info = self._delete_cluster_http_info(request)
        return self._call_api(**http_info)

    def delete_cluster_async_invoker(self, request):
        http_info = self._delete_cluster_http_info(request)
        return AsyncInvoker(self, http_info)

    def _delete_cluster_http_info(self, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v3/{project_id}/clusters/{cluster_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteClusterResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']

        query_params = []

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def expand_cluster_disk_async(self, request):
        r"""扩容集群磁盘容量

        ### 功能介绍
        
        对指定集群的指定节点类型扩容单盘容量。
        
        ### 接口约束
        
        - 扩容后的单盘容量必须大于当前容量，且必须为100的整数倍（支持增加磁盘的集群为10的整数倍）。
        - 上限按节点类型区分：frontend不超过2000GB，zookeeper不超过1000GB，regionserver不超过30000GB，backend与server不超过账号配额上限。
        - HBase集群仅regionserver支持磁盘容量扩容。
        - 本接口当前仅支持按需集群。包周期集群、存算分离（计算组）集群的同类操作请通过控制台完成。
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for ExpandClusterDisk
        :type request: :class:`huaweicloudsdkcloudtable.v3.ExpandClusterDiskRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.ExpandClusterDiskResponse`
        """
        http_info = self._expand_cluster_disk_http_info(request)
        return self._call_api(**http_info)

    def expand_cluster_disk_async_invoker(self, request):
        http_info = self._expand_cluster_disk_http_info(request)
        return AsyncInvoker(self, http_info)

    def _expand_cluster_disk_http_info(self, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v3/{project_id}/clusters/{cluster_id}/disks/expand",
            "request_type": request.__class__.__name__,
            "response_type": "ExpandClusterDiskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']

        query_params = []

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def expand_cluster_nodes_async(self, request):
        r"""扩容集群节点

        ### 功能介绍
        
        对指定集群的指定节点类型进行水平扩容，增加该类型的节点数量。
        
        ### 接口约束
        
        - 扩容后的节点总数必须大于当前节点数，上限由引擎与账号配额决定，可通过[查询规格列表](x-wc://file&#x3D;zh-cn_topic_0000002837920165.html)接口获取取值范围。
        - Doris与StarRocks的FE节点数必须为奇数。
        - ClickHouse的server节点数：dual部署模式与多可用区集群要求为偶数，singleReplica部署模式无奇偶限制。
        - node_num语义为扩容后的节点总数，非新增数量。
        - ClickHouse的zookeeper节点数量固定为3。
        - 本接口当前仅支持按需集群。包周期集群、存算分离（计算组）集群的同类操作请通过控制台完成。
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for ExpandClusterNodes
        :type request: :class:`huaweicloudsdkcloudtable.v3.ExpandClusterNodesRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.ExpandClusterNodesResponse`
        """
        http_info = self._expand_cluster_nodes_http_info(request)
        return self._call_api(**http_info)

    def expand_cluster_nodes_async_invoker(self, request):
        http_info = self._expand_cluster_nodes_http_info(request)
        return AsyncInvoker(self, http_info)

    def _expand_cluster_nodes_http_info(self, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v3/{project_id}/clusters/{cluster_id}/nodes",
            "request_type": request.__class__.__name__,
            "response_type": "ExpandClusterNodesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']

        query_params = []

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_backup_jobs_async(self, request):
        r"""查询备份任务列表

        ### 功能介绍
        
        查询指定集群的备份任务列表，支持按任务类型、关键字与排序字段过滤并分页返回。
        
        ### 接口约束
        
        当前仅StarRocks集群支持备份与恢复能力。
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for ListBackupJobs
        :type request: :class:`huaweicloudsdkcloudtable.v3.ListBackupJobsRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.ListBackupJobsResponse`
        """
        http_info = self._list_backup_jobs_http_info(request)
        return self._call_api(**http_info)

    def list_backup_jobs_async_invoker(self, request):
        http_info = self._list_backup_jobs_http_info(request)
        return AsyncInvoker(self, http_info)

    def _list_backup_jobs_http_info(self, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v3/{project_id}/clusters/{cluster_id}/backup-jobs",
            "request_type": request.__class__.__name__,
            "response_type": "ListBackupJobsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']

        query_params = []
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'job_type' in local_var_params:
            query_params.append(('job_type', local_var_params['job_type']))
        if 'keyword' in local_var_params:
            query_params.append(('keyword', local_var_params['keyword']))
        if 'sort_key' in local_var_params:
            query_params.append(('sort_key', local_var_params['sort_key']))
        if 'sort_dir' in local_var_params:
            query_params.append(('sort_dir', local_var_params['sort_dir']))

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_backup_restore_tasks_async(self, request):
        r"""查询恢复任务列表

        ### 功能介绍
        
        查询指定集群的备份与恢复任务列表，支持按任务类型（BACKUP备份、RESTORE 恢复）与任务ID过滤，并可按开始时间或结束时间排序分页返回。
        
        ### 接口约束
        
        无
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for ListBackupRestoreTasks
        :type request: :class:`huaweicloudsdkcloudtable.v3.ListBackupRestoreTasksRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.ListBackupRestoreTasksResponse`
        """
        http_info = self._list_backup_restore_tasks_http_info(request)
        return self._call_api(**http_info)

    def list_backup_restore_tasks_async_invoker(self, request):
        http_info = self._list_backup_restore_tasks_http_info(request)
        return AsyncInvoker(self, http_info)

    def _list_backup_restore_tasks_http_info(self, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v3/{project_id}/clusters/{cluster_id}/backup-restore-tasks",
            "request_type": request.__class__.__name__,
            "response_type": "ListBackupRestoreTasksResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']

        query_params = []
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'task_type' in local_var_params:
            query_params.append(('task_type', local_var_params['task_type']))
        if 'task_id' in local_var_params:
            query_params.append(('task_id', local_var_params['task_id']))
        if 'sort_key' in local_var_params:
            query_params.append(('sort_key', local_var_params['sort_key']))
        if 'sort_dir' in local_var_params:
            query_params.append(('sort_dir', local_var_params['sort_dir']))

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_backups_async(self, request):
        r"""查询备份列表

        ### 功能介绍
        
        本接口用于查询指定集群的备份列表，支持按备份来源、关键字及排序字段进行过滤与分页返回，旨在帮助用户在数据恢复场景中高效浏览已有备份并精准定位目标数据。
        
        ### 接口约束
        
        当前仅StarRocks集群支持备份与恢复能力。
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for ListBackups
        :type request: :class:`huaweicloudsdkcloudtable.v3.ListBackupsRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.ListBackupsResponse`
        """
        http_info = self._list_backups_http_info(request)
        return self._call_api(**http_info)

    def list_backups_async_invoker(self, request):
        http_info = self._list_backups_http_info(request)
        return AsyncInvoker(self, http_info)

    def _list_backups_http_info(self, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v3/{project_id}/clusters/{cluster_id}/backups",
            "request_type": request.__class__.__name__,
            "response_type": "ListBackupsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']

        query_params = []
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'backup_source' in local_var_params:
            query_params.append(('backup_source', local_var_params['backup_source']))
        if 'keyword' in local_var_params:
            query_params.append(('keyword', local_var_params['keyword']))
        if 'sort_key' in local_var_params:
            query_params.append(('sort_key', local_var_params['sort_key']))
        if 'sort_dir' in local_var_params:
            query_params.append(('sort_dir', local_var_params['sort_dir']))

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_click_house_shards_async(self, request):
        r"""查询分片信息

        ### 功能介绍
        
        本接口用于查询ClickHouse集群的分片信息，返回各逻辑集群（v_cluster_name）下的分片与节点对应关系，适用于集群缩容前获取分片与节点的映射关系，以便准确选取待下线的节点ID。
        
        ### 接口约束
        
        本接口仅适用于ClickHouse集群，其他引擎的集群不涉及分片信息。
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for ListClickHouseShards
        :type request: :class:`huaweicloudsdkcloudtable.v3.ListClickHouseShardsRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.ListClickHouseShardsResponse`
        """
        http_info = self._list_click_house_shards_http_info(request)
        return self._call_api(**http_info)

    def list_click_house_shards_async_invoker(self, request):
        http_info = self._list_click_house_shards_http_info(request)
        return AsyncInvoker(self, http_info)

    def _list_click_house_shards_http_info(self, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v3/{project_id}/clusters/{cluster_id}/shard-info",
            "request_type": request.__class__.__name__,
            "response_type": "ListClickHouseShardsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']

        query_params = []

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_cluster_instances_async(self, request):
        r"""查询集群实例列表

        ### 功能介绍
        
        本接口用于查询指定集群的节点列表，返回节点名称、IP、节点ID、节点类型及是否为主节点等详细信息，适用于重启单个节点前确认节点名称，或在非ClickHouse集群缩容前选择待下线节点的场景。ClickHouse集群缩容请改用[查询分片信息](x-wc://file&#x3D;zh-cn_topic_0000002838000149.html)接口获取节点ID。
        
        ### 接口约束
        
        无
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for ListClusterInstances
        :type request: :class:`huaweicloudsdkcloudtable.v3.ListClusterInstancesRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.ListClusterInstancesResponse`
        """
        http_info = self._list_cluster_instances_http_info(request)
        return self._call_api(**http_info)

    def list_cluster_instances_async_invoker(self, request):
        http_info = self._list_cluster_instances_http_info(request)
        return AsyncInvoker(self, http_info)

    def _list_cluster_instances_http_info(self, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v3/{project_id}/clusters/{cluster_id}/instances",
            "request_type": request.__class__.__name__,
            "response_type": "ListClusterInstancesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']

        query_params = []

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_clusters_async(self, request):
        r"""查询集群列表

        ### 功能介绍
        查询当前项目下的集群列表。
        
        ### 接口约束
        无
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for ListClusters
        :type request: :class:`huaweicloudsdkcloudtable.v3.ListClustersRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.ListClustersResponse`
        """
        http_info = self._list_clusters_http_info(request)
        return self._call_api(**http_info)

    def list_clusters_async_invoker(self, request):
        http_info = self._list_clusters_http_info(request)
        return AsyncInvoker(self, http_info)

    def _list_clusters_http_info(self, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v3/{project_id}/clusters",
            "request_type": request.__class__.__name__,
            "response_type": "ListClustersResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'enterprise_project_id' in local_var_params:
            query_params.append(('enterprise_project_id', local_var_params['enterprise_project_id']))
        if 'cluster_id' in local_var_params:
            query_params.append(('cluster_id', local_var_params['cluster_id']))
        if 'cluster_name' in local_var_params:
            query_params.append(('cluster_name', local_var_params['cluster_name']))

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_flavors_async(self, request):
        r"""查询规格列表

        ### 功能介绍
        
        本接口用于查询指定引擎的可用规格清单，适用于创建集群、变更规格或扩容节点前的选型参考。支持通过datastore_type和datastore_version参数灵活筛选，不传参数时默认返回全部引擎及版本的规格。
        
        返回内容包括各规格的CPU、内存、节点类型、磁盘容量范围，以及各磁盘类型与规格在各可用区的售卖状态（normal表示可购买，sellout表示售罄）。
        
        ### 接口约束
        
        无
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for ListFlavors
        :type request: :class:`huaweicloudsdkcloudtable.v3.ListFlavorsRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.ListFlavorsResponse`
        """
        http_info = self._list_flavors_http_info(request)
        return self._call_api(**http_info)

    def list_flavors_async_invoker(self, request):
        http_info = self._list_flavors_http_info(request)
        return AsyncInvoker(self, http_info)

    def _list_flavors_http_info(self, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v3/{project_id}/flavors",
            "request_type": request.__class__.__name__,
            "response_type": "ListFlavorsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'datastore_type' in local_var_params:
            query_params.append(('datastore_type', local_var_params['datastore_type']))
        if 'datastore_version' in local_var_params:
            query_params.append(('datastore_version', local_var_params['datastore_version']))

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def restart_cluster_async(self, request):
        r"""重启集群

        ### 功能介绍
        
        本接口用于重启指定集群的节点，支持全量重启与滚动重启两种模式：不传请求体或传空对象时全量重启所有节点，适用于集群整体不可用需恢复的场景。当restart_mode设为rolling_restart时，按instance_type指定的节点类型逐个重启，其余节点继续提供读写服务，适用于需在业务可读写前提下进行滚动重启的场景。
        
        ### 接口约束
        
        - 集群需要处于运行中（ACTIVE）状态。存在进行中的变更或备份、恢复任务时请求会被拒绝。
        - restart_mode为rolling_restart时，instance_type必填，取值须与集群引擎匹配。
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for RestartCluster
        :type request: :class:`huaweicloudsdkcloudtable.v3.RestartClusterRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.RestartClusterResponse`
        """
        http_info = self._restart_cluster_http_info(request)
        return self._call_api(**http_info)

    def restart_cluster_async_invoker(self, request):
        http_info = self._restart_cluster_http_info(request)
        return AsyncInvoker(self, http_info)

    def _restart_cluster_http_info(self, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v3/{project_id}/clusters/{cluster_id}/restart",
            "request_type": request.__class__.__name__,
            "response_type": "RestartClusterResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']

        query_params = []

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def restart_instance_async(self, request):
        r"""重启节点

        ### 功能介绍
        
        重启指定集群的指定节点，用于节点异常恢复。
        
        ### 接口约束
        
        - 一次调用只重启一个节点，instance_name需要取自[查询集群实例列表](x-wc://file&#x3D;zh-cn_topic_0000002809760208.html)接口返回的节点名称。
        - 集群处于运行中（ACTIVE）状态，且不能存在进行中的变更任务。
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for RestartInstance
        :type request: :class:`huaweicloudsdkcloudtable.v3.RestartInstanceRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.RestartInstanceResponse`
        """
        http_info = self._restart_instance_http_info(request)
        return self._call_api(**http_info)

    def restart_instance_async_invoker(self, request):
        http_info = self._restart_instance_http_info(request)
        return AsyncInvoker(self, http_info)

    def _restart_instance_http_info(self, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v3/{project_id}/clusters/{cluster_id}/restart-instance",
            "request_type": request.__class__.__name__,
            "response_type": "RestartInstanceResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']

        query_params = []

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def restore_backup_async(self, request):
        r"""恢复备份

        ### 功能介绍
        
        本接口用于将指定备份恢复到目标集群，适用于数据误删回滚、历史备份恢复至当前集群或跨集群恢复等典型场景。
        
        支持灵活的数据恢复策略，若不传database_mappings参数，则按备份内容全量恢复库表。若传入该参数，则仅恢复指定的库表对象至目标库名和表名。
        
        接口提交成功后返回恢复任务ID（task_id），由于恢复过程为异步执行，需通过调用[查询恢复任务详情](x-wc://file&#x3D;zh-cn_topic_0000002809920234.html)接口轮询监控，直至任务完成。
        
        ### 接口约束
        
        - 当前仅StarRocks集群支持备份与恢复能力。
        - 目标集群需要处于运行中（ACTIVE）状态，且引擎与版本需要与备份一致，否则请求会被拒绝。
        - 备份需要处于可用状态，正在备份的备份不可用于恢复。
        - 同一集群同时只允许一个恢复任务执行，存在运行中的恢复任务时发起新的恢复会被拒绝。
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for RestoreBackup
        :type request: :class:`huaweicloudsdkcloudtable.v3.RestoreBackupRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.RestoreBackupResponse`
        """
        http_info = self._restore_backup_http_info(request)
        return self._call_api(**http_info)

    def restore_backup_async_invoker(self, request):
        http_info = self._restore_backup_http_info(request)
        return AsyncInvoker(self, http_info)

    def _restore_backup_http_info(self, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v3/{project_id}/clusters/{cluster_id}/backups/{backup_id}/restore",
            "request_type": request.__class__.__name__,
            "response_type": "RestoreBackupResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']
        if 'backup_id' in local_var_params:
            path_params['backup_id'] = local_var_params['backup_id']

        query_params = []

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_backup_async(self, request):
        r"""查询备份详情

        ### 功能介绍
        
        本接口用于查询指定备份的详情，返回备份信息及包含的数据库对象列表。适用于数据恢复前核对备份的引擎版本与对象范围，以确保恢复操作的准确性。
        
        ### 接口约束
        
        当前仅StarRocks集群支持备份与恢复能力。
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for ShowBackup
        :type request: :class:`huaweicloudsdkcloudtable.v3.ShowBackupRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.ShowBackupResponse`
        """
        http_info = self._show_backup_http_info(request)
        return self._call_api(**http_info)

    def show_backup_async_invoker(self, request):
        http_info = self._show_backup_http_info(request)
        return AsyncInvoker(self, http_info)

    def _show_backup_http_info(self, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v3/{project_id}/clusters/{cluster_id}/backups/{backup_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowBackupResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']
        if 'backup_id' in local_var_params:
            path_params['backup_id'] = local_var_params['backup_id']

        query_params = []

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_backup_job_async(self, request):
        r"""查询备份任务详情

        ### 功能介绍
        
        查询指定备份任务的详情，包含任务配置与备份的数据库对象列表。
        
        ### 接口约束
        
        无
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for ShowBackupJob
        :type request: :class:`huaweicloudsdkcloudtable.v3.ShowBackupJobRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.ShowBackupJobResponse`
        """
        http_info = self._show_backup_job_http_info(request)
        return self._call_api(**http_info)

    def show_backup_job_async_invoker(self, request):
        http_info = self._show_backup_job_http_info(request)
        return AsyncInvoker(self, http_info)

    def _show_backup_job_http_info(self, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v3/{project_id}/clusters/{cluster_id}/backup-jobs/{job_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowBackupJobResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']
        if 'job_id' in local_var_params:
            path_params['job_id'] = local_var_params['job_id']

        query_params = []

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_backup_restore_task_async(self, request):
        r"""查询恢复任务详情

        ### 功能介绍
        
        查询指定备份恢复任务的详情，包含任务状态、恢复进度与库表映射，该接口为同步接口。
        
        ### 接口约束
        
        无
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for ShowBackupRestoreTask
        :type request: :class:`huaweicloudsdkcloudtable.v3.ShowBackupRestoreTaskRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.ShowBackupRestoreTaskResponse`
        """
        http_info = self._show_backup_restore_task_http_info(request)
        return self._call_api(**http_info)

    def show_backup_restore_task_async_invoker(self, request):
        http_info = self._show_backup_restore_task_http_info(request)
        return AsyncInvoker(self, http_info)

    def _show_backup_restore_task_http_info(self, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v3/{project_id}/clusters/{cluster_id}/backup-restore-tasks/{task_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowBackupRestoreTaskResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']
        if 'task_id' in local_var_params:
            path_params['task_id'] = local_var_params['task_id']

        query_params = []

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_cluster_detail_async(self, request):
        r"""查询集群详情

        ### 功能介绍
        
        查询指定集群的详情，返回集群基础信息、网络配置、节点实例、操作结果以及创建时间与更新时间。
        
        ### 接口约束
        
        集群处于创建中（BUILD）时节点实例尚未就绪，此时查询会被拒绝。请在集群进入运行中（ACTIVE）后查询。
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for ShowClusterDetail
        :type request: :class:`huaweicloudsdkcloudtable.v3.ShowClusterDetailRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.ShowClusterDetailResponse`
        """
        http_info = self._show_cluster_detail_http_info(request)
        return self._call_api(**http_info)

    def show_cluster_detail_async_invoker(self, request):
        http_info = self._show_cluster_detail_http_info(request)
        return AsyncInvoker(self, http_info)

    def _show_cluster_detail_http_info(self, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v3/{project_id}/clusters/{cluster_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowClusterDetailResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']

        query_params = []

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_cluster_job_async(self, request):
        r"""查询任务状态

        ### 功能介绍
        
        本接口用于查询指定异步任务的执行状态，适用于调用创建集群、扩缩容集群节点、变更规格、磁盘扩容/增加、重启集群或实例等异步操作后，确认任务是否已执行完毕。
        
        ### 接口约束
        
        - 只读接口，可反复轮询，建议轮询间隔不小于5秒。历史任务记录会被周期性清理，超过保留期后查询不到该任务记录。
        - 本接口只接受集群类异步任务返回的job_id，备份任务与恢复任务的标识不属于本接口的查询范围。
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for ShowClusterJob
        :type request: :class:`huaweicloudsdkcloudtable.v3.ShowClusterJobRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.ShowClusterJobResponse`
        """
        http_info = self._show_cluster_job_http_info(request)
        return self._call_api(**http_info)

    def show_cluster_job_async_invoker(self, request):
        http_info = self._show_cluster_job_http_info(request)
        return AsyncInvoker(self, http_info)

    def _show_cluster_job_http_info(self, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v3/{project_id}/jobs/{job_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowClusterJobResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'job_id' in local_var_params:
            path_params['job_id'] = local_var_params['job_id']

        query_params = []

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def shrink_cluster_nodes_async(self, request):
        r"""缩容集群

        ### 功能介绍
        
        按指定的待下线节点列表对集群缩容，下线节点所在节点类型的数量随之减少。
        
        ### 接口约束
        
        - 需在node_list中列出待下线节点的ID，每次1-50个，节点需处于可用状态，ID取自[查询集群实例列表](x-wc://file&#x3D;zh-cn_topic_0000002809760208.html)接口返回的instance_id。
        - ClickHouse集群缩容还需指定v_cluster_name和target_node_list，两者取值均来自[查询分片信息](x-wc://file&#x3D;zh-cn_topic_0000002838000149.html)接口，双副本（dual）集群目标节点数必须为偶数。
        - 缩容后各组件节点数不得低于副本下限：HBase的RegionServer不得少于2个。Doris、StarRocks的FE和BE均不得少于3个。ClickHouse双副本（dual）集群要求缩容前节点数不少于4个、单次固定缩减2个节点，单副本（singleReplica）集群要求缩容前节点数不少于3个、单次固定缩减1个节点，两者缩容后均至少保留2个节点。
        - 本接口当前仅支持按需集群。包周期集群、存算分离（计算组）集群的同类操作请通过控制台完成。
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for ShrinkClusterNodes
        :type request: :class:`huaweicloudsdkcloudtable.v3.ShrinkClusterNodesRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.ShrinkClusterNodesResponse`
        """
        http_info = self._shrink_cluster_nodes_http_info(request)
        return self._call_api(**http_info)

    def shrink_cluster_nodes_async_invoker(self, request):
        http_info = self._shrink_cluster_nodes_http_info(request)
        return AsyncInvoker(self, http_info)

    def _shrink_cluster_nodes_http_info(self, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v3/{project_id}/clusters/{cluster_id}/scale-in",
            "request_type": request.__class__.__name__,
            "response_type": "ShrinkClusterNodesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']

        query_params = []

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_backup_job_async(self, request):
        r"""更新备份任务

        ### 功能介绍
        
        本接口用于更新指定备份任务的配置，适用于调整已有任务的执行周期、保留份数、启用状态或备份对象范围等场景。
        
        支持修改任务名称、备份对象范围、执行周期、保留份数、启用状态及描述，但任务类型在创建后不可变更。
        
        ### 接口约束
        
        - 请求体必须包含job_name，其余字段未传入时保持原有值。
        - 定时任务的start_time、interval_days、retention_count未传时同样沿用现有配置。修改前建议先调用[查询备份任务详情](x-wc://file&#x3D;zh-cn_topic_0000002809760220.html)接口获取当前配置。
        - 仅SCHEDULED任务支持更新。
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for UpdateBackupJob
        :type request: :class:`huaweicloudsdkcloudtable.v3.UpdateBackupJobRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.UpdateBackupJobResponse`
        """
        http_info = self._update_backup_job_http_info(request)
        return self._call_api(**http_info)

    def update_backup_job_async_invoker(self, request):
        http_info = self._update_backup_job_http_info(request)
        return AsyncInvoker(self, http_info)

    def _update_backup_job_http_info(self, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v3/{project_id}/clusters/{cluster_id}/backup-jobs/{job_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateBackupJobResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']
        if 'job_id' in local_var_params:
            path_params['job_id'] = local_var_params['job_id']

        query_params = []

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_cluster_flavor_async(self, request):
        r"""变更集群规格

        ### 功能介绍
        
        变更指定集群中某一节点类型的规格，并按请求Body参数中的restart_mode重启相关节点。
        
        ### 接口约束
        
        - 一次调用只能变更一种节点类型，由path参数instance_type指定。
        - 目标规格须在[查询规格列表](x-wc://file&#x3D;zh-cn_topic_0000002837920165.html)接口返回的可选规格内，否则请求会被拒绝。
        - restart_mode为rolling_restart时，按节点逐个重启，仅Doris、HBase、StarRocks支持。
        - 本接口当前仅支持按需集群。包周期集群、存算分离（计算组）集群的同类操作请通过控制台完成。
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for UpdateClusterFlavor
        :type request: :class:`huaweicloudsdkcloudtable.v3.UpdateClusterFlavorRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.UpdateClusterFlavorResponse`
        """
        http_info = self._update_cluster_flavor_http_info(request)
        return self._call_api(**http_info)

    def update_cluster_flavor_async_invoker(self, request):
        http_info = self._update_cluster_flavor_http_info(request)
        return AsyncInvoker(self, http_info)

    def _update_cluster_flavor_http_info(self, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v3/{project_id}/clusters/{cluster_id}/flavor/{instance_type}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateClusterFlavorResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']
        if 'instance_type' in local_var_params:
            path_params['instance_type'] = local_var_params['instance_type']

        query_params = []

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_cluster_info_async(self, request):
        r"""修改集群信息

        ### 功能介绍
        
        修改指定集群的别名，或替换集群绑定的安全组。修改集群别名为同步操作，修改安全组为异步操作，异步操作返回任务ID后可调用[查询任务状态](x-wc://file&#x3D;zh-cn_topic_0000002809760214.html)接口跟踪进度。
        
        ### 接口约束
        
        - cluster_alias与sg_id_list必须且只能传入其中一项，同时传入或都不传入时请求会被拒绝。
        - 仅运行中（ACTIVE）状态的集群可修改。
        
        Please refer to HUAWEI cloud API Explorer for details.


        :param request: Request instance for UpdateClusterInfo
        :type request: :class:`huaweicloudsdkcloudtable.v3.UpdateClusterInfoRequest`
        :rtype: :class:`huaweicloudsdkcloudtable.v3.UpdateClusterInfoResponse`
        """
        http_info = self._update_cluster_info_http_info(request)
        return self._call_api(**http_info)

    def update_cluster_info_async_invoker(self, request):
        http_info = self._update_cluster_info_http_info(request)
        return AsyncInvoker(self, http_info)

    def _update_cluster_info_http_info(self, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v3/{project_id}/clusters/{cluster_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateClusterInfoResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']

        query_params = []

        header_params = {}
        if 'x_language' in local_var_params:
            header_params['X-Language'] = local_var_params['x_language']

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = ['APIGatewayToken']

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def _call_api(self, **kwargs):
        try:
            kwargs["async_request"] = True
            return self.do_http_request(**kwargs)
        except TypeError:
            import inspect
            params = inspect.signature(self.do_http_request).parameters
            http_info = {param_name: kwargs.get(param_name) for param_name in params if param_name in kwargs}
            return self.do_http_request(**http_info)

    def call_api(self, resource_path, method, path_params=None, query_params=None, header_params=None, body=None,
                 post_params=None, cname=None, response_type=None, response_headers=None, auth_settings=None,
                 collection_formats=None, request_type=None):
        """Makes the HTTP request and returns deserialized data.

        :param resource_path: Path to method endpoint.
        :param method: Method to call.
        :param path_params: Path parameters in the url.
        :param query_params: Query parameters in the url.
        :param header_params: Header parameters to be
            placed in the request header.
        :param body: Request body.
        :param post_params: Request post form parameters,
            for `application/x-www-form-urlencoded`, `multipart/form-data`.
        :param cname: Used for obs endpoint.
        :param auth_settings: Auth Settings names for the request.
        :param response_type: Response data type.
        :param response_headers: Header should be added to response data.
        :param collection_formats: dict of collection formats for path, query,
            header, and post parameters.
        :param request_type: Request data type.
        :return:
            Return the response directly.
        """
        return self.do_http_request(
            method=method,
            resource_path=resource_path,
            path_params=path_params,
            query_params=query_params,
            header_params=header_params,
            body=body,
            post_params=post_params,
            cname=cname,
            response_type=response_type,
            response_headers=response_headers,
            collection_formats=collection_formats,
            request_type=request_type,
	        async_request=True)
