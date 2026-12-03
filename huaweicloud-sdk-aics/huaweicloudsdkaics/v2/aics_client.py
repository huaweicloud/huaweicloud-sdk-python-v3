# coding: utf-8

from __future__ import absolute_import

import importlib
import warnings

from huaweicloudsdkcore.client import Client, ClientBuilder
from huaweicloudsdkcore.utils import http_utils
from huaweicloudsdkcore.sdk_stream_request import SdkStreamRequest

try:
    from huaweicloudsdkcore.invoker.invoker import SyncInvoker
except ImportError as e:
    warnings.warn(str(e) + ", please check if you are using the same versions of 'huaweicloudsdkcore' and 'huaweicloudsdkaics'")


class AicsClient(Client):
    def __init__(self):
        super().__init__()
        self.model_package = importlib.import_module("huaweicloudsdkaics.v2.model")

    @classmethod
    def new_builder(cls, clazz=None):
        if not clazz:
            client_builder = ClientBuilder(cls)
        else:
            if clazz.__name__ != "AicsClient":
                raise TypeError("client type error, support client type is AicsClient")
            client_builder = ClientBuilder(clazz)

        

        return client_builder

    def list_capacity_evaluation(self, request):
        r"""查询规格容量评估-ListCapacityEvaluation

        在未创建超节点并准备创建超节点时，用户通过指定可用区ID和规格列表查询对应超节点是否还有容量可供创建。
        node_types和hypernode_types二选一，不可同时传或都不传。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListCapacityEvaluation
        :type request: :class:`huaweicloudsdkaics.v2.ListCapacityEvaluationRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ListCapacityEvaluationResponse`
        """
        http_info = self._list_capacity_evaluation_http_info(request)
        return self._call_api(**http_info)

    def list_capacity_evaluation_invoker(self, request):
        http_info = self._list_capacity_evaluation_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_capacity_evaluation_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/capacity-evaluation",
            "request_type": request.__class__.__name__,
            "response_type": "ListCapacityEvaluationResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'marker' in local_var_params:
            query_params.append(('marker', local_var_params['marker']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'hypernode_types' in local_var_params:
            query_params.append(('hypernode_types', local_var_params['hypernode_types']))
            collection_formats['hypernode_types'] = 'multi'
        if 'node_types' in local_var_params:
            query_params.append(('node_types', local_var_params['node_types']))
            collection_formats['node_types'] = 'multi'
        if 'availability_zone_id' in local_var_params:
            query_params.append(('availability_zone_id', local_var_params['availability_zone_id']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_cluster_capacity_evaluation(self, request):
        r"""查询集群可售情况--ListClusterCapacityEvaluation

        在集群中需要进行超节点扩容时，用户可通过指定集群ID和规格列表查询对应的超节点是否还有容量可供创建。注意如果集群内没有超节点，请使用capacity-evaluation查询。
        node_types和hypernode_types二选一，不可同时传或都不传。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListClusterCapacityEvaluation
        :type request: :class:`huaweicloudsdkaics.v2.ListClusterCapacityEvaluationRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ListClusterCapacityEvaluationResponse`
        """
        http_info = self._list_cluster_capacity_evaluation_http_info(request)
        return self._call_api(**http_info)

    def list_cluster_capacity_evaluation_invoker(self, request):
        http_info = self._list_cluster_capacity_evaluation_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_cluster_capacity_evaluation_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/cluster-capacity-evaluation",
            "request_type": request.__class__.__name__,
            "response_type": "ListClusterCapacityEvaluationResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'marker' in local_var_params:
            query_params.append(('marker', local_var_params['marker']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'hypernode_types' in local_var_params:
            query_params.append(('hypernode_types', local_var_params['hypernode_types']))
            collection_formats['hypernode_types'] = 'multi'
        if 'node_types' in local_var_params:
            query_params.append(('node_types', local_var_params['node_types']))
            collection_formats['node_types'] = 'multi'
        if 'cluster_id' in local_var_params:
            query_params.append(('cluster_id', local_var_params['cluster_id']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_hyper_group_capacity_evaluation(self, request):
        r"""查询超节点组可售情况--ListHyperGroupCapacityEvaluation

        在超节点组中需要进行超节点扩容时，通过指定超节点组ID和规格列表查询对应超节点是否还有容量可供创建。注意如果超节点组内没有超节点，请使用capacity-evaluation查询。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListHyperGroupCapacityEvaluation
        :type request: :class:`huaweicloudsdkaics.v2.ListHyperGroupCapacityEvaluationRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ListHyperGroupCapacityEvaluationResponse`
        """
        http_info = self._list_hyper_group_capacity_evaluation_http_info(request)
        return self._call_api(**http_info)

    def list_hyper_group_capacity_evaluation_invoker(self, request):
        http_info = self._list_hyper_group_capacity_evaluation_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_hyper_group_capacity_evaluation_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/hyper-group-capacity-evaluation",
            "request_type": request.__class__.__name__,
            "response_type": "ListHyperGroupCapacityEvaluationResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'marker' in local_var_params:
            query_params.append(('marker', local_var_params['marker']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'hypernode_types' in local_var_params:
            query_params.append(('hypernode_types', local_var_params['hypernode_types']))
            collection_formats['hypernode_types'] = 'multi'
        if 'hyper_group_id' in local_var_params:
            query_params.append(('hyper_group_id', local_var_params['hyper_group_id']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_cluster(self, request):
        r"""创建集群-CreateCluster

        在系统中创建一个集群。适用于以下场景：当用户需要创建超节点时可以通过此接口创建集群。接口返回集群ID，可以作为创建超节点的参数之一。创建同名集群时接口将返回相应错误信息。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateCluster
        :type request: :class:`huaweicloudsdkaics.v2.CreateClusterRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.CreateClusterResponse`
        """
        http_info = self._create_cluster_http_info(request)
        return self._call_api(**http_info)

    def create_cluster_invoker(self, request):
        http_info = self._create_cluster_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_cluster_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v2/{project_id}/clusters",
            "request_type": request.__class__.__name__,
            "response_type": "CreateClusterResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_cluster(self, request):
        r"""删除集群-DeleteCluster

        通过集群ID删除用户的集群。适用于以下场景：用户删除超节点资源后，如果不继续使用该集群，可以调用此接口删除。删除前需保证集群下没有任何其他关联资源。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteCluster
        :type request: :class:`huaweicloudsdkaics.v2.DeleteClusterRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.DeleteClusterResponse`
        """
        http_info = self._delete_cluster_http_info(request)
        return self._call_api(**http_info)

    def delete_cluster_invoker(self, request):
        http_info = self._delete_cluster_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_cluster_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v2/{project_id}/clusters/{cluster_id}",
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

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_cluster_statistics(self, request):
        r"""查询集群资源统计-ListClusterStatistics

        批量查询指定集群下的资源统计信息，包括超节点数量、超节点子节点数量、单计算节点数量及故障数量。支持通过集群ID列表进行批量查询。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListClusterStatistics
        :type request: :class:`huaweicloudsdkaics.v2.ListClusterStatisticsRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ListClusterStatisticsResponse`
        """
        http_info = self._list_cluster_statistics_http_info(request)
        return self._call_api(**http_info)

    def list_cluster_statistics_invoker(self, request):
        http_info = self._list_cluster_statistics_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_cluster_statistics_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/clusters/statistics",
            "request_type": request.__class__.__name__,
            "response_type": "ListClusterStatisticsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'cluster_ids' in local_var_params:
            query_params.append(('cluster_ids', local_var_params['cluster_ids']))
            collection_formats['cluster_ids'] = 'multi'
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'marker' in local_var_params:
            query_params.append(('marker', local_var_params['marker']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_clusters(self, request):
        r"""列举集群信息-ListClusters

        获取该用户项目下所有的集群信息。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListClusters
        :type request: :class:`huaweicloudsdkaics.v2.ListClustersRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ListClustersResponse`
        """
        http_info = self._list_clusters_http_info(request)
        return self._call_api(**http_info)

    def list_clusters_invoker(self, request):
        http_info = self._list_clusters_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_clusters_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/clusters",
            "request_type": request.__class__.__name__,
            "response_type": "ListClustersResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'availability_zone_id' in local_var_params:
            query_params.append(('availability_zone_id', local_var_params['availability_zone_id']))
        if 'cluster_id' in local_var_params:
            query_params.append(('cluster_id', local_var_params['cluster_id']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'marker' in local_var_params:
            query_params.append(('marker', local_var_params['marker']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_cluster(self, request):
        r"""获取集群详情-ShowCluster

        通过集群ID获取用户的集群详情。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowCluster
        :type request: :class:`huaweicloudsdkaics.v2.ShowClusterRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ShowClusterResponse`
        """
        http_info = self._show_cluster_http_info(request)
        return self._call_api(**http_info)

    def show_cluster_invoker(self, request):
        http_info = self._show_cluster_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_cluster_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/clusters/{cluster_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowClusterResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_cluster(self, request):
        r"""更新集群-UpdateCluster

        更新集群名称或描述。支持部分更新，name 和 description 至少传一个。修改名称时校验同 project 下名称不重复。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateCluster
        :type request: :class:`huaweicloudsdkaics.v2.UpdateClusterRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.UpdateClusterResponse`
        """
        http_info = self._update_cluster_http_info(request)
        return self._call_api(**http_info)

    def update_cluster_invoker(self, request):
        http_info = self._update_cluster_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_cluster_http_info(cls, request):
        http_info = {
            "method": "PUT",
            "resource_path": "/v2/{project_id}/clusters/{cluster_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateClusterResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_feature_configs(self, request):
        r"""查询特性配置列表-ListFeatureConfigs

        此接口主要功能是查询特性配置列表，可以与Console配合加载不同的功能。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListFeatureConfigs
        :type request: :class:`huaweicloudsdkaics.v2.ListFeatureConfigsRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ListFeatureConfigsResponse`
        """
        http_info = self._list_feature_configs_http_info(request)
        return self._call_api(**http_info)

    def list_feature_configs_invoker(self, request):
        http_info = self._list_feature_configs_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_feature_configs_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/feature-configs",
            "request_type": request.__class__.__name__,
            "response_type": "ListFeatureConfigsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = ["X-Request-Id", ]

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_hyper_group(self, request):
        r"""创建超节点组-CreateHyperGroup

        在指定集群下创建一个超节点组。适用场景：用户需要预先规划多个超节点的通信域。创建同名组（同租户）时返回 409。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateHyperGroup
        :type request: :class:`huaweicloudsdkaics.v2.CreateHyperGroupRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.CreateHyperGroupResponse`
        """
        http_info = self._create_hyper_group_http_info(request)
        return self._call_api(**http_info)

    def create_hyper_group_invoker(self, request):
        http_info = self._create_hyper_group_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_hyper_group_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v2/{project_id}/hyper-groups",
            "request_type": request.__class__.__name__,
            "response_type": "CreateHyperGroupResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_hyper_group(self, request):
        r"""删除超节点组-DeleteHyperGroup

        通过超节点组ID删除超节点组。组内仍包含超节点时返回 403 Forbidden。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteHyperGroup
        :type request: :class:`huaweicloudsdkaics.v2.DeleteHyperGroupRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.DeleteHyperGroupResponse`
        """
        http_info = self._delete_hyper_group_http_info(request)
        return self._call_api(**http_info)

    def delete_hyper_group_invoker(self, request):
        http_info = self._delete_hyper_group_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_hyper_group_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v2/{project_id}/hyper-groups/{hyper_group_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteHyperGroupResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'hyper_group_id' in local_var_params:
            path_params['hyper_group_id'] = local_var_params['hyper_group_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_hyper_groups(self, request):
        r"""查询超节点组列表-ListHyperGroups

        查询指定项目下的超节点组列表，支持通过id和cluster_id筛选，支持分页。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListHyperGroups
        :type request: :class:`huaweicloudsdkaics.v2.ListHyperGroupsRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ListHyperGroupsResponse`
        """
        http_info = self._list_hyper_groups_http_info(request)
        return self._call_api(**http_info)

    def list_hyper_groups_invoker(self, request):
        http_info = self._list_hyper_groups_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_hyper_groups_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/hyper-groups",
            "request_type": request.__class__.__name__,
            "response_type": "ListHyperGroupsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'id' in local_var_params:
            query_params.append(('id', local_var_params['id']))
        if 'cluster_id' in local_var_params:
            query_params.append(('cluster_id', local_var_params['cluster_id']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'marker' in local_var_params:
            query_params.append(('marker', local_var_params['marker']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_hyper_group(self, request):
        r"""获取超节点组详情-ShowHyperGroup

        通过超节点组ID获取超节点组详情。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowHyperGroup
        :type request: :class:`huaweicloudsdkaics.v2.ShowHyperGroupRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ShowHyperGroupResponse`
        """
        http_info = self._show_hyper_group_http_info(request)
        return self._call_api(**http_info)

    def show_hyper_group_invoker(self, request):
        http_info = self._show_hyper_group_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_hyper_group_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/hyper-groups/{hyper_group_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowHyperGroupResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'hyper_group_id' in local_var_params:
            path_params['hyper_group_id'] = local_var_params['hyper_group_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_hypernode(self, request):
        r"""创建超节点-CreateHypernode

        创建超节点。适用于以下场景：用户需要一次性创建多台同规格超节点计算资源时，可通过此接口批量创建。创建前需确保已创建集群或超节点组。
        包周期创建返回订单ID，可通过订单ID在CBC控制台查看订单详情。按需创建无CBC订单号，响应不返回order_id，仅返回batch_id。
        当成功发放数量低于1时，整体失败并退款。
        超节点的登录鉴权方式包括两种：密钥对、密码。为安全起见，推荐使用密钥对方式。 - 密钥对 指使用密钥对作为超节点的鉴权方式。 接口调用方法：使用keypair_name字段，指定超节点登录时使用的密钥文件。 - 密码 指使用设置初始密码方式作为超节点的鉴权方式，此时，您可以通过用户名密码方式登录超节点，Linux操作系统时为root用户的初始密码。 接口调用方法：使用admin_password字段，指定管理员账号的初始登录密码。 对于镜像已安装Cloud-init的Linux云服务器，如果需要使用密文密码，可以使用user_data字段进行密码注入。 (user_data字段和admin_password字段互斥，不能同时传入。) - 镜像密码 使用Linux操作系统私有镜像创建云服务器，支持使用私有镜像的密码。 接口调用方法：使用预设密码的私有镜像，无需指定keypair_name、admin_password字段。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateHypernode
        :type request: :class:`huaweicloudsdkaics.v2.CreateHypernodeRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.CreateHypernodeResponse`
        """
        http_info = self._create_hypernode_http_info(request)
        return self._call_api(**http_info)

    def create_hypernode_invoker(self, request):
        http_info = self._create_hypernode_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_hypernode_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v2/{project_id}/hypernodes",
            "request_type": request.__class__.__name__,
            "response_type": "CreateHypernodeResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}
        if 'x_client_token' in local_var_params:
            header_params['X-Client-Token'] = local_var_params['x_client_token']

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_hypernode(self, request):
        r"""删除按需超节点-DeleteHypernode

        删除按需超节点。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteHypernode
        :type request: :class:`huaweicloudsdkaics.v2.DeleteHypernodeRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.DeleteHypernodeResponse`
        """
        http_info = self._delete_hypernode_http_info(request)
        return self._call_api(**http_info)

    def delete_hypernode_invoker(self, request):
        http_info = self._delete_hypernode_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_hypernode_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v2/{project_id}/hypernodes/{hypernode_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteHypernodeResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'hypernode_id' in local_var_params:
            path_params['hypernode_id'] = local_var_params['hypernode_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_hypernode_metadata(self, request):
        r"""删除超节点元数据-DeleteHypernodeMetadata

        删除超节点的指定元数据key。超节点存在但key不存在时静默返回204。
        不允许删除黑名单中的key或以_sys_开头的key。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteHypernodeMetadata
        :type request: :class:`huaweicloudsdkaics.v2.DeleteHypernodeMetadataRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.DeleteHypernodeMetadataResponse`
        """
        http_info = self._delete_hypernode_metadata_http_info(request)
        return self._call_api(**http_info)

    def delete_hypernode_metadata_invoker(self, request):
        http_info = self._delete_hypernode_metadata_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_hypernode_metadata_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v2/{project_id}/hypernodes/{hypernode_id}/metadata/{key}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteHypernodeMetadataResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'hypernode_id' in local_var_params:
            path_params['hypernode_id'] = local_var_params['hypernode_id']
        if 'key' in local_var_params:
            path_params['key'] = local_var_params['key']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_hypernodes(self, request):
        r"""列举超节点信息-ListHypernodes

        获取该用户项目下所有的超节点信息。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListHypernodes
        :type request: :class:`huaweicloudsdkaics.v2.ListHypernodesRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ListHypernodesResponse`
        """
        http_info = self._list_hypernodes_http_info(request)
        return self._call_api(**http_info)

    def list_hypernodes_invoker(self, request):
        http_info = self._list_hypernodes_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_hypernodes_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/hypernodes",
            "request_type": request.__class__.__name__,
            "response_type": "ListHypernodesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'cluster_id' in local_var_params:
            query_params.append(('cluster_id', local_var_params['cluster_id']))
        if 'hyper_group_id' in local_var_params:
            query_params.append(('hyper_group_id', local_var_params['hyper_group_id']))
        if 'hypernode_ids' in local_var_params:
            query_params.append(('hypernode_ids', local_var_params['hypernode_ids']))
            collection_formats['hypernode_ids'] = 'multi'
        if 'hypernode_type' in local_var_params:
            query_params.append(('hypernode_type', local_var_params['hypernode_type']))
        if 'name' in local_var_params:
            query_params.append(('name', local_var_params['name']))
        if 'arch' in local_var_params:
            query_params.append(('arch', local_var_params['arch']))
        if 'generation' in local_var_params:
            query_params.append(('generation', local_var_params['generation']))
        if 'status' in local_var_params:
            query_params.append(('status', local_var_params['status']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'marker' in local_var_params:
            query_params.append(('marker', local_var_params['marker']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_hypernode(self, request):
        r"""查询超节点详情-ShowHypernode

        通过超节点ID获取超节点详情。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowHypernode
        :type request: :class:`huaweicloudsdkaics.v2.ShowHypernodeRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ShowHypernodeResponse`
        """
        http_info = self._show_hypernode_http_info(request)
        return self._call_api(**http_info)

    def show_hypernode_invoker(self, request):
        http_info = self._show_hypernode_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_hypernode_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/hypernodes/{hypernode_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowHypernodeResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'hypernode_id' in local_var_params:
            path_params['hypernode_id'] = local_var_params['hypernode_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_hypernode_metadata(self, request):
        r"""更新超节点元数据-UpdateHypernodeMetadata

        更新超节点元数据。已存在的key更新value，不存在的key新增（非全量替换）。
        单次请求最多10个键值对，更新后metadata总数不能超过80。
        不允许传入黑名单中的key或以_sys_开头的key。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateHypernodeMetadata
        :type request: :class:`huaweicloudsdkaics.v2.UpdateHypernodeMetadataRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.UpdateHypernodeMetadataResponse`
        """
        http_info = self._update_hypernode_metadata_http_info(request)
        return self._call_api(**http_info)

    def update_hypernode_metadata_invoker(self, request):
        http_info = self._update_hypernode_metadata_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_hypernode_metadata_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v2/{project_id}/hypernodes/{hypernode_id}/metadata",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateHypernodeMetadataResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'hypernode_id' in local_var_params:
            path_params['hypernode_id'] = local_var_params['hypernode_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def count_hypernodes_by_tag(self, request):
        r"""按标签条件统计超节点数量-CountHypernodesByTag

        按标签条件统计超节点数量接口，用于根据标签、资源名称或资源 ID 等组合条件，统计指定项目下符合条件的超节点实例总数。
        该接口适用于以下场景：仅需获取匹配资源数量、无需分页列表时的快速统计。请求体过滤条件与按标签分页查询超节点列表接口相同。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CountHypernodesByTag
        :type request: :class:`huaweicloudsdkaics.v2.CountHypernodesByTagRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.CountHypernodesByTagResponse`
        """
        http_info = self._count_hypernodes_by_tag_http_info(request)
        return self._call_api(**http_info)

    def count_hypernodes_by_tag_invoker(self, request):
        http_info = self._count_hypernodes_by_tag_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _count_hypernodes_by_tag_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v2/{project_id}/hypernodes/resource-instances/count",
            "request_type": request.__class__.__name__,
            "response_type": "CountHypernodesByTagResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_hypernode_tags(self, request):
        r"""创建或覆盖超节点标签-CreateHypernodeTags

        创建或覆盖超节点标签接口，用于为指定超节点实例批量创建或覆盖用户标签。若标签键已存在则更新其取值，若不存在则新增标签。
        该接口适用于以下场景：为超节点打标签以便分类管理、批量更新已有标签取值等。单次请求中标签键不可重复，单资源用户标签数量上限为 20 个。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateHypernodeTags
        :type request: :class:`huaweicloudsdkaics.v2.CreateHypernodeTagsRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.CreateHypernodeTagsResponse`
        """
        http_info = self._create_hypernode_tags_http_info(request)
        return self._call_api(**http_info)

    def create_hypernode_tags_invoker(self, request):
        http_info = self._create_hypernode_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_hypernode_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v2/{project_id}/hypernodes/{hypernode_id}/tags/create",
            "request_type": request.__class__.__name__,
            "response_type": "CreateHypernodeTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'hypernode_id' in local_var_params:
            path_params['hypernode_id'] = local_var_params['hypernode_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_hypernode_tags(self, request):
        r"""删除超节点标签-DeleteHypernodeTags

        删除超节点标签接口，用于为指定超节点实例批量删除用户标签，按请求体中的标签键删除对应标签。
        该接口适用于以下场景：清理不再使用的标签、批量解绑标签等。若待删除的标签不存在，接口仍返回成功（幂等）；删除场景仅校验标签键非空。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteHypernodeTags
        :type request: :class:`huaweicloudsdkaics.v2.DeleteHypernodeTagsRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.DeleteHypernodeTagsResponse`
        """
        http_info = self._delete_hypernode_tags_http_info(request)
        return self._call_api(**http_info)

    def delete_hypernode_tags_invoker(self, request):
        http_info = self._delete_hypernode_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_hypernode_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v2/{project_id}/hypernodes/{hypernode_id}/tags/delete",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteHypernodeTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'hypernode_id' in local_var_params:
            path_params['hypernode_id'] = local_var_params['hypernode_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_hypernode_tags(self, request):
        r"""查询超节点标签-ListHypernodeTags

        查询超节点标签接口，用于获取指定超节点实例上已绑定的全部用户标签。
        该接口适用于以下场景：查看单个超节点的标签详情、标签变更前的核对等。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListHypernodeTags
        :type request: :class:`huaweicloudsdkaics.v2.ListHypernodeTagsRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ListHypernodeTagsResponse`
        """
        http_info = self._list_hypernode_tags_http_info(request)
        return self._call_api(**http_info)

    def list_hypernode_tags_invoker(self, request):
        http_info = self._list_hypernode_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_hypernode_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/hypernodes/{hypernode_id}/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListHypernodeTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'hypernode_id' in local_var_params:
            path_params['hypernode_id'] = local_var_params['hypernode_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_hypernodes_by_tag(self, request):
        r"""按标签条件分页查询超节点列表-ListHypernodesByTag

        按标签条件分页查询超节点列表接口，用于根据标签、资源名称或资源 ID 等组合条件，分页查询指定项目下符合条件的超节点实例列表。
        该接口适用于以下场景：控制台按标签筛选超节点、导出满足条件的资源清单等。请求体过滤条件与统计接口相同，分页通过 query 参数 limit、offset 控制。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListHypernodesByTag
        :type request: :class:`huaweicloudsdkaics.v2.ListHypernodesByTagRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ListHypernodesByTagResponse`
        """
        http_info = self._list_hypernodes_by_tag_http_info(request)
        return self._call_api(**http_info)

    def list_hypernodes_by_tag_invoker(self, request):
        http_info = self._list_hypernodes_by_tag_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_hypernodes_by_tag_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v2/{project_id}/hypernodes/resource-instances/filter",
            "request_type": request.__class__.__name__,
            "response_type": "ListHypernodesByTagResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_project_hypernode_tags(self, request):
        r"""查询项目下超节点已使用的标签-ListProjectHypernodeTags

        查询项目下超节点已使用标签接口，用于获取指定项目中所有超节点资源已绑定的标签，并按标签键聚合返回各键下出现过的取值集合。
        该接口适用于以下场景：控制台标签输入联想、查看项目内标签使用情况、配置标签策略前的标签盘点等。
        查询完成后，将返回标签键列表及每个键对应的取值去重集合。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListProjectHypernodeTags
        :type request: :class:`huaweicloudsdkaics.v2.ListProjectHypernodeTagsRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ListProjectHypernodeTagsResponse`
        """
        http_info = self._list_project_hypernode_tags_http_info(request)
        return self._call_api(**http_info)

    def list_project_hypernode_tags_invoker(self, request):
        http_info = self._list_project_hypernode_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_project_hypernode_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/hypernodes/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListProjectHypernodeTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_hypernode_types(self, request):
        r"""查询超节点规格列表-ListHypernodeTypes

        查询指定项目下当前用户可见的超节点规格列表，仅返回有权限访问的规格。
        接口保障最终一致性。该接口为公开接口，需要用户Token鉴权。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListHypernodeTypes
        :type request: :class:`huaweicloudsdkaics.v2.ListHypernodeTypesRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ListHypernodeTypesResponse`
        """
        http_info = self._list_hypernode_types_http_info(request)
        return self._call_api(**http_info)

    def list_hypernode_types_invoker(self, request):
        http_info = self._list_hypernode_types_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_hypernode_types_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/hypernode-types",
            "request_type": request.__class__.__name__,
            "response_type": "ListHypernodeTypesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'family' in local_var_params:
            query_params.append(('family', local_var_params['family']))
        if 'status' in local_var_params:
            query_params.append(('status', local_var_params['status']))
        if 'arch' in local_var_params:
            query_params.append(('arch', local_var_params['arch']))
        if 'generation' in local_var_params:
            query_params.append(('generation', local_var_params['generation']))
        if 'hypernode_form' in local_var_params:
            query_params.append(('hypernode_form', local_var_params['hypernode_form']))
        if 'marker' in local_var_params:
            query_params.append(('marker', local_var_params['marker']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_hypernode_type(self, request):
        r"""查询超节点规格详情-ShowHypernodeType

        查询指定超节点规格的详细信息，仅返回当前用户有权限访问的规格。
        接口保障强一致性。该接口为公开接口，需要用户Token鉴权。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowHypernodeType
        :type request: :class:`huaweicloudsdkaics.v2.ShowHypernodeTypeRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ShowHypernodeTypeResponse`
        """
        http_info = self._show_hypernode_type_http_info(request)
        return self._call_api(**http_info)

    def show_hypernode_type_invoker(self, request):
        http_info = self._show_hypernode_type_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_hypernode_type_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/hypernode-types/{hypernode_type_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowHypernodeTypeResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'hypernode_type_id' in local_var_params:
            path_params['hypernode_type_id'] = local_var_params['hypernode_type_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_image_hypernode_type_families(self, request):
        r"""查询镜像规格族-ListImageHypernodeTypeFamilies

        查询指定镜像支持的超节点规格族列表。
        该接口适用于以下场景：当用户需要了解某个镜像支持哪些超节点规格族时，可通过此接口查询。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListImageHypernodeTypeFamilies
        :type request: :class:`huaweicloudsdkaics.v2.ListImageHypernodeTypeFamiliesRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ListImageHypernodeTypeFamiliesResponse`
        """
        http_info = self._list_image_hypernode_type_families_http_info(request)
        return self._call_api(**http_info)

    def list_image_hypernode_type_families_invoker(self, request):
        http_info = self._list_image_hypernode_type_families_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_image_hypernode_type_families_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/images/{image_id}/hypernode-type-families",
            "request_type": request.__class__.__name__,
            "response_type": "ListImageHypernodeTypeFamiliesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'image_id' in local_var_params:
            path_params['image_id'] = local_var_params['image_id']

        query_params = []
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'marker' in local_var_params:
            query_params.append(('marker', local_var_params['marker']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_image_node_types(self, request):
        r"""查询镜像节点规格-ListImageNodeTypes

        查询指定镜像支持的节点规格列表。
        该接口适用于以下场景：当用户需要了解某个镜像支持哪些节点规格时，可通过此接口查询。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListImageNodeTypes
        :type request: :class:`huaweicloudsdkaics.v2.ListImageNodeTypesRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ListImageNodeTypesResponse`
        """
        http_info = self._list_image_node_types_http_info(request)
        return self._call_api(**http_info)

    def list_image_node_types_invoker(self, request):
        http_info = self._list_image_node_types_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_image_node_types_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/images/{image_id}/node-types",
            "request_type": request.__class__.__name__,
            "response_type": "ListImageNodeTypesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'image_id' in local_var_params:
            path_params['image_id'] = local_var_params['image_id']

        query_params = []
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'marker' in local_var_params:
            query_params.append(('marker', local_var_params['marker']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_images(self, request):
        r"""查询镜像列表-ListImages

        查询支持的镜像列表接口用于根据指定条件分页查询满足条件的所有镜像(不包含私有镜像)。
        该接口适用于以下场景：当用户需要查找特定镜像或选择合适的镜像版本进行部署时，可通过此接口获取符合条件的镜像列表。
        使用该接口的前提条件是镜像仓库已存在且用户具有访问权限。查询操作完成后，将返回满足条件的镜像列表，包括IMS镜像ID、名称、架构、状态等。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListImages
        :type request: :class:`huaweicloudsdkaics.v2.ListImagesRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ListImagesResponse`
        """
        http_info = self._list_images_http_info(request)
        return self._call_api(**http_info)

    def list_images_invoker(self, request):
        http_info = self._list_images_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_images_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/images",
            "request_type": request.__class__.__name__,
            "response_type": "ListImagesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'marker' in local_var_params:
            query_params.append(('marker', local_var_params['marker']))
        if 'image_ids' in local_var_params:
            query_params.append(('image_ids', local_var_params['image_ids']))
            collection_formats['image_ids'] = 'multi'
        if 'name' in local_var_params:
            query_params.append(('name', local_var_params['name']))
        if 'arch' in local_var_params:
            query_params.append(('arch', local_var_params['arch']))
        if 'hypernode_type_id' in local_var_params:
            query_params.append(('hypernode_type_id', local_var_params['hypernode_type_id']))
        if 'node_type_id' in local_var_params:
            query_params.append(('node_type_id', local_var_params['node_type_id']))
        if 'status' in local_var_params:
            query_params.append(('status', local_var_params['status']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def attach_node_interface(self, request):
        r"""节点绑定VPC网卡-AttachNodeInterface

        节点绑定VPC网卡
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for AttachNodeInterface
        :type request: :class:`huaweicloudsdkaics.v2.AttachNodeInterfaceRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.AttachNodeInterfaceResponse`
        """
        http_info = self._attach_node_interface_http_info(request)
        return self._call_api(**http_info)

    def attach_node_interface_invoker(self, request):
        http_info = self._attach_node_interface_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _attach_node_interface_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v2/{project_id}/nodes/{node_id}/interface-attachments",
            "request_type": request.__class__.__name__,
            "response_type": "AttachNodeInterfaceResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'node_id' in local_var_params:
            path_params['node_id'] = local_var_params['node_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def attach_node_volume(self, request):
        r"""节点绑定磁盘-AttachNodeVolume

        节点绑定磁盘
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for AttachNodeVolume
        :type request: :class:`huaweicloudsdkaics.v2.AttachNodeVolumeRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.AttachNodeVolumeResponse`
        """
        http_info = self._attach_node_volume_http_info(request)
        return self._call_api(**http_info)

    def attach_node_volume_invoker(self, request):
        http_info = self._attach_node_volume_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _attach_node_volume_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v2/{project_id}/nodes/{node_id}/volume-attachments",
            "request_type": request.__class__.__name__,
            "response_type": "AttachNodeVolumeResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'node_id' in local_var_params:
            path_params['node_id'] = local_var_params['node_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_create_nodes(self, request):
        r"""批量创建节点-BatchCreateNodes

        批量创建节点。适用于以下场景：用户需要创建独立的节点时，可通过此接口创建。
        节点不隶属于任何超节点。
        支持批量创建。包周期创建返回订单ID，可通过订单ID在CBC控制台查看订单详情。按需创建无CBC订单号，响应不返回order_id，仅返回batch_id。
        节点的登录鉴权方式包括两种：密钥对、密码。为安全起见，推荐使用密钥对方式。 - 密钥对 指使用密钥对作为节点的鉴权方式。 接口调用方法：使用keypair_name字段，指定节点登录时使用的密钥文件。 - 密码 指使用设置初始密码方式作为节点的鉴权方式，此时，您可以通过用户名密码方式登录节点，Linux操作系统时为root用户的初始密码。 接口调用方法：使用admin_password字段，指定管理员账号的初始登录密码。 对于镜像已安装Cloud-init的Linux云服务器，如果需要使用密文密码，可以使用user_data字段进行密码注入。 (user_data字段和admin_password字段互斥，不能同时传入。) - 镜像密码 使用Linux操作系统私有镜像创建云服务器，支持使用私有镜像的密码。 接口调用方法：使用预设密码的私有镜像，无需指定keypair_name、admin_password字段。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchCreateNodes
        :type request: :class:`huaweicloudsdkaics.v2.BatchCreateNodesRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.BatchCreateNodesResponse`
        """
        http_info = self._batch_create_nodes_http_info(request)
        return self._call_api(**http_info)

    def batch_create_nodes_invoker(self, request):
        http_info = self._batch_create_nodes_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_create_nodes_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v2/{project_id}/nodes",
            "request_type": request.__class__.__name__,
            "response_type": "BatchCreateNodesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}
        if 'x_client_token' in local_var_params:
            header_params['X-Client-Token'] = local_var_params['x_client_token']

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_delete_nodes(self, request):
        r"""批量删除按需节点-BatchDeleteNodes

        批量删除按需（postPaid）独立节点，独立节点不隶属于任何超节点。
        status为ERROR/STARTING/STOPPING/REBOOTING/RUNNING/STOPPED允许删除，status为REIMAGING/REINSTALLING/TERMINATING并且携带status_reason时允许删除，其余状态不可删除。
        单次最多删除50个节点。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchDeleteNodes
        :type request: :class:`huaweicloudsdkaics.v2.BatchDeleteNodesRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.BatchDeleteNodesResponse`
        """
        http_info = self._batch_delete_nodes_http_info(request)
        return self._call_api(**http_info)

    def batch_delete_nodes_invoker(self, request):
        http_info = self._batch_delete_nodes_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_delete_nodes_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v2/{project_id}/nodes/batch-delete",
            "request_type": request.__class__.__name__,
            "response_type": "BatchDeleteNodesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_reboot_nodes(self, request):
        r"""节点批量重启-BatchRebootNodes

        节点批量重启
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchRebootNodes
        :type request: :class:`huaweicloudsdkaics.v2.BatchRebootNodesRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.BatchRebootNodesResponse`
        """
        http_info = self._batch_reboot_nodes_http_info(request)
        return self._call_api(**http_info)

    def batch_reboot_nodes_invoker(self, request):
        http_info = self._batch_reboot_nodes_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_reboot_nodes_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v2/{project_id}/nodes/batch-reboot",
            "request_type": request.__class__.__name__,
            "response_type": "BatchRebootNodesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_reimage_nodes(self, request):
        r"""节点批量切换操作系统-BatchReimageNodes

        节点批量切换操作系统
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchReimageNodes
        :type request: :class:`huaweicloudsdkaics.v2.BatchReimageNodesRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.BatchReimageNodesResponse`
        """
        http_info = self._batch_reimage_nodes_http_info(request)
        return self._call_api(**http_info)

    def batch_reimage_nodes_invoker(self, request):
        http_info = self._batch_reimage_nodes_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_reimage_nodes_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v2/{project_id}/nodes/batch-reimage",
            "request_type": request.__class__.__name__,
            "response_type": "BatchReimageNodesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_reinstall_nodes(self, request):
        r"""节点批量重装操作系统-BatchReinstallNodes

        节点批量重装操作系统
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchReinstallNodes
        :type request: :class:`huaweicloudsdkaics.v2.BatchReinstallNodesRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.BatchReinstallNodesResponse`
        """
        http_info = self._batch_reinstall_nodes_http_info(request)
        return self._call_api(**http_info)

    def batch_reinstall_nodes_invoker(self, request):
        http_info = self._batch_reinstall_nodes_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_reinstall_nodes_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v2/{project_id}/nodes/batch-reinstall",
            "request_type": request.__class__.__name__,
            "response_type": "BatchReinstallNodesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_start_nodes(self, request):
        r"""节点批量开机--BatchStartNodes

        节点批量开机
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchStartNodes
        :type request: :class:`huaweicloudsdkaics.v2.BatchStartNodesRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.BatchStartNodesResponse`
        """
        http_info = self._batch_start_nodes_http_info(request)
        return self._call_api(**http_info)

    def batch_start_nodes_invoker(self, request):
        http_info = self._batch_start_nodes_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_start_nodes_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v2/{project_id}/nodes/batch-start",
            "request_type": request.__class__.__name__,
            "response_type": "BatchStartNodesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def batch_stop_nodes(self, request):
        r"""节点批量关机-BatchStopNodes

        节点批量关机接口
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BatchStopNodes
        :type request: :class:`huaweicloudsdkaics.v2.BatchStopNodesRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.BatchStopNodesResponse`
        """
        http_info = self._batch_stop_nodes_http_info(request)
        return self._call_api(**http_info)

    def batch_stop_nodes_invoker(self, request):
        http_info = self._batch_stop_nodes_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _batch_stop_nodes_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v2/{project_id}/nodes/batch-stop",
            "request_type": request.__class__.__name__,
            "response_type": "BatchStopNodesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def bind_node_publicip(self, request):
        r"""节点绑定EIP-BindNodePublicip

        节点绑定弹性公网IP
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for BindNodePublicip
        :type request: :class:`huaweicloudsdkaics.v2.BindNodePublicipRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.BindNodePublicipResponse`
        """
        http_info = self._bind_node_publicip_http_info(request)
        return self._call_api(**http_info)

    def bind_node_publicip_invoker(self, request):
        http_info = self._bind_node_publicip_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _bind_node_publicip_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v2/{project_id}/nodes/{node_id}/publicips",
            "request_type": request.__class__.__name__,
            "response_type": "BindNodePublicipResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'node_id' in local_var_params:
            path_params['node_id'] = local_var_params['node_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_node_metadata(self, request):
        r"""删除节点元数据-DeleteNodeMetadata

        删除节点的指定元数据key。节点存在但key不存在时静默返回204。
        不允许删除系统保留key或以_sys_开头的key。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteNodeMetadata
        :type request: :class:`huaweicloudsdkaics.v2.DeleteNodeMetadataRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.DeleteNodeMetadataResponse`
        """
        http_info = self._delete_node_metadata_http_info(request)
        return self._call_api(**http_info)

    def delete_node_metadata_invoker(self, request):
        http_info = self._delete_node_metadata_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_node_metadata_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v2/{project_id}/nodes/{node_id}/metadata/{key}",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteNodeMetadataResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'node_id' in local_var_params:
            path_params['node_id'] = local_var_params['node_id']
        if 'key' in local_var_params:
            path_params['key'] = local_var_params['key']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def detach_node_interface(self, request):
        r"""节点解绑VPC网卡-DetachNodeInterface

        节点解绑VPC网卡
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DetachNodeInterface
        :type request: :class:`huaweicloudsdkaics.v2.DetachNodeInterfaceRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.DetachNodeInterfaceResponse`
        """
        http_info = self._detach_node_interface_http_info(request)
        return self._call_api(**http_info)

    def detach_node_interface_invoker(self, request):
        http_info = self._detach_node_interface_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _detach_node_interface_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v2/{project_id}/nodes/{node_id}/interface-attachments/{port_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DetachNodeInterfaceResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'node_id' in local_var_params:
            path_params['node_id'] = local_var_params['node_id']
        if 'port_id' in local_var_params:
            path_params['port_id'] = local_var_params['port_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def detach_node_volume(self, request):
        r"""节点解绑磁盘-DetachNodeVolume

        节点解绑磁盘
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DetachNodeVolume
        :type request: :class:`huaweicloudsdkaics.v2.DetachNodeVolumeRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.DetachNodeVolumeResponse`
        """
        http_info = self._detach_node_volume_http_info(request)
        return self._call_api(**http_info)

    def detach_node_volume_invoker(self, request):
        http_info = self._detach_node_volume_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _detach_node_volume_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v2/{project_id}/nodes/{node_id}/volume-attachments/{volume_id}",
            "request_type": request.__class__.__name__,
            "response_type": "DetachNodeVolumeResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'node_id' in local_var_params:
            path_params['node_id'] = local_var_params['node_id']
        if 'volume_id' in local_var_params:
            path_params['volume_id'] = local_var_params['volume_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_nodes(self, request):
        r"""查询用户节点列表--ListNodes

        分页查询用户节点列表，注意：如果节点status_reason不为空，说明节点对应操作失败
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListNodes
        :type request: :class:`huaweicloudsdkaics.v2.ListNodesRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ListNodesResponse`
        """
        http_info = self._list_nodes_http_info(request)
        return self._call_api(**http_info)

    def list_nodes_invoker(self, request):
        http_info = self._list_nodes_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_nodes_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/nodes",
            "request_type": request.__class__.__name__,
            "response_type": "ListNodesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'marker' in local_var_params:
            query_params.append(('marker', local_var_params['marker']))
        if 'cluster_id' in local_var_params:
            query_params.append(('cluster_id', local_var_params['cluster_id']))
        if 'hyper_group_id' in local_var_params:
            query_params.append(('hyper_group_id', local_var_params['hyper_group_id']))
        if 'hypernode_id' in local_var_params:
            query_params.append(('hypernode_id', local_var_params['hypernode_id']))
        if 'hypernode_ids' in local_var_params:
            query_params.append(('hypernode_ids', local_var_params['hypernode_ids']))
            collection_formats['hypernode_ids'] = 'multi'
        if 'node_ids' in local_var_params:
            query_params.append(('node_ids', local_var_params['node_ids']))
            collection_formats['node_ids'] = 'multi'
        if 'node_type' in local_var_params:
            query_params.append(('node_type', local_var_params['node_type']))
        if 'name' in local_var_params:
            query_params.append(('name', local_var_params['name']))
        if 'availability_zone_id' in local_var_params:
            query_params.append(('availability_zone_id', local_var_params['availability_zone_id']))
        if 'status' in local_var_params:
            query_params.append(('status', local_var_params['status']))
        if 'tags' in local_var_params:
            query_params.append(('tags', local_var_params['tags']))
            collection_formats['tags'] = 'multi'
        if 'arch' in local_var_params:
            query_params.append(('arch', local_var_params['arch']))
        if 'generation' in local_var_params:
            query_params.append(('generation', local_var_params['generation']))
        if 'node_category' in local_var_params:
            query_params.append(('node_category', local_var_params['node_category']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_node(self, request):
        r"""查询节点服务器-ShowNode

        根据节点ID查询节点服务器详情，注意：如果节点status_reason不为空，说明节点对应操作失败
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowNode
        :type request: :class:`huaweicloudsdkaics.v2.ShowNodeRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ShowNodeResponse`
        """
        http_info = self._show_node_http_info(request)
        return self._call_api(**http_info)

    def show_node_invoker(self, request):
        http_info = self._show_node_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_node_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/nodes/{node_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowNodeResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'node_id' in local_var_params:
            path_params['node_id'] = local_var_params['node_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def unbind_node_publicip(self, request):
        r"""节点解绑EIP-UnbindNodePublicip

        节点解绑弹性公网IP
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UnbindNodePublicip
        :type request: :class:`huaweicloudsdkaics.v2.UnbindNodePublicipRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.UnbindNodePublicipResponse`
        """
        http_info = self._unbind_node_publicip_http_info(request)
        return self._call_api(**http_info)

    def unbind_node_publicip_invoker(self, request):
        http_info = self._unbind_node_publicip_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _unbind_node_publicip_http_info(cls, request):
        http_info = {
            "method": "DELETE",
            "resource_path": "/v2/{project_id}/nodes/{node_id}/publicips/{publicip_id}",
            "request_type": request.__class__.__name__,
            "response_type": "UnbindNodePublicipResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'node_id' in local_var_params:
            path_params['node_id'] = local_var_params['node_id']
        if 'publicip_id' in local_var_params:
            path_params['publicip_id'] = local_var_params['publicip_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def update_node_metadata(self, request):
        r"""更新节点元数据-UpdateNodeMetadata

        更新节点元数据。已存在的key更新value，不存在的key新增（非全量替换）。
        单次请求最多10个键值对，更新后metadata总数不能超过80。
        不允许使用系统保留key或以_sys_开头的key。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for UpdateNodeMetadata
        :type request: :class:`huaweicloudsdkaics.v2.UpdateNodeMetadataRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.UpdateNodeMetadataResponse`
        """
        http_info = self._update_node_metadata_http_info(request)
        return self._call_api(**http_info)

    def update_node_metadata_invoker(self, request):
        http_info = self._update_node_metadata_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _update_node_metadata_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v2/{project_id}/nodes/{node_id}/metadata",
            "request_type": request.__class__.__name__,
            "response_type": "UpdateNodeMetadataResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'node_id' in local_var_params:
            path_params['node_id'] = local_var_params['node_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_node_health(self, request):
        r"""查询节点健康状态列表-ListNodeHealth

        分页查询指定集群下节点的健康状态列表。
        支持通过 hypernode_id 或 node_category 筛选节点。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListNodeHealth
        :type request: :class:`huaweicloudsdkaics.v2.ListNodeHealthRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ListNodeHealthResponse`
        """
        http_info = self._list_node_health_http_info(request)
        return self._call_api(**http_info)

    def list_node_health_invoker(self, request):
        http_info = self._list_node_health_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_node_health_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/node-health/{cluster_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ListNodeHealthResponse"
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
        if 'marker' in local_var_params:
            query_params.append(('marker', local_var_params['marker']))
        if 'node_category' in local_var_params:
            query_params.append(('node_category', local_var_params['node_category']))
        if 'hypernode_id' in local_var_params:
            query_params.append(('hypernode_id', local_var_params['hypernode_id']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_node_health_summary(self, request):
        r"""查询节点健康状态统计-ShowNodeHealthSummary

        查询节点健康状态统计，按健康状态分组返回节点数量。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowNodeHealthSummary
        :type request: :class:`huaweicloudsdkaics.v2.ShowNodeHealthSummaryRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ShowNodeHealthSummaryResponse`
        """
        http_info = self._show_node_health_summary_http_info(request)
        return self._call_api(**http_info)

    def show_node_health_summary_invoker(self, request):
        http_info = self._show_node_health_summary_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_node_health_summary_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/node-health/{cluster_id}/summary",
            "request_type": request.__class__.__name__,
            "response_type": "ShowNodeHealthSummaryResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'cluster_id' in local_var_params:
            path_params['cluster_id'] = local_var_params['cluster_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def count_nodes_by_tag(self, request):
        r"""按标签条件统计节点数量-CountNodesByTag

        按标签条件统计节点数量接口，用于根据标签、资源名称或资源 ID 等组合条件，统计指定项目下符合条件的节点实例总数。
        该接口适用于以下场景：仅需获取匹配资源数量、无需分页列表时的快速统计。请求体过滤条件与按标签分页查询节点列表接口相同。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CountNodesByTag
        :type request: :class:`huaweicloudsdkaics.v2.CountNodesByTagRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.CountNodesByTagResponse`
        """
        http_info = self._count_nodes_by_tag_http_info(request)
        return self._call_api(**http_info)

    def count_nodes_by_tag_invoker(self, request):
        http_info = self._count_nodes_by_tag_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _count_nodes_by_tag_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v2/{project_id}/nodes/resource-instances/count",
            "request_type": request.__class__.__name__,
            "response_type": "CountNodesByTagResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def create_node_tags(self, request):
        r"""创建或覆盖节点标签-CreateNodeTags

        创建或覆盖节点标签接口，用于为指定节点实例批量创建或覆盖用户标签。若标签键已存在则更新其取值，若不存在则新增标签。
        该接口适用于以下场景：为节点打标签以便分类管理、批量更新已有标签取值等。单次请求中标签键不可重复，单资源用户标签数量上限为 20 个。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for CreateNodeTags
        :type request: :class:`huaweicloudsdkaics.v2.CreateNodeTagsRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.CreateNodeTagsResponse`
        """
        http_info = self._create_node_tags_http_info(request)
        return self._call_api(**http_info)

    def create_node_tags_invoker(self, request):
        http_info = self._create_node_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _create_node_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v2/{project_id}/nodes/{node_id}/tags/create",
            "request_type": request.__class__.__name__,
            "response_type": "CreateNodeTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'node_id' in local_var_params:
            path_params['node_id'] = local_var_params['node_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def delete_node_tags(self, request):
        r"""删除节点标签-DeleteNodeTags

        删除节点标签接口，用于为指定节点实例批量删除用户标签，按请求体中的标签键删除对应标签。
        该接口适用于以下场景：清理不再使用的标签、批量解绑标签等。若待删除的标签不存在，接口仍返回成功（幂等）；删除场景仅校验标签键非空。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for DeleteNodeTags
        :type request: :class:`huaweicloudsdkaics.v2.DeleteNodeTagsRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.DeleteNodeTagsResponse`
        """
        http_info = self._delete_node_tags_http_info(request)
        return self._call_api(**http_info)

    def delete_node_tags_invoker(self, request):
        http_info = self._delete_node_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _delete_node_tags_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v2/{project_id}/nodes/{node_id}/tags/delete",
            "request_type": request.__class__.__name__,
            "response_type": "DeleteNodeTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'node_id' in local_var_params:
            path_params['node_id'] = local_var_params['node_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_node_tags(self, request):
        r"""查询节点标签-ListNodeTags

        查询节点标签接口，用于获取指定节点实例上已绑定的全部用户标签。
        该接口适用于以下场景：查看单个节点的标签详情、标签变更前的核对等。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListNodeTags
        :type request: :class:`huaweicloudsdkaics.v2.ListNodeTagsRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ListNodeTagsResponse`
        """
        http_info = self._list_node_tags_http_info(request)
        return self._call_api(**http_info)

    def list_node_tags_invoker(self, request):
        http_info = self._list_node_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_node_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/nodes/{node_id}/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListNodeTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'node_id' in local_var_params:
            path_params['node_id'] = local_var_params['node_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_nodes_by_tag(self, request):
        r"""按标签条件分页查询节点列表-ListNodesByTag

        按标签条件分页查询节点列表接口，用于根据标签、资源名称或资源 ID 等组合条件，分页查询指定项目下符合条件的节点实例列表。
        该接口适用于以下场景：控制台按标签筛选节点、导出满足条件的资源清单等。请求体过滤条件与统计接口相同，分页通过 query 参数 limit、offset 控制。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListNodesByTag
        :type request: :class:`huaweicloudsdkaics.v2.ListNodesByTagRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ListNodesByTagResponse`
        """
        http_info = self._list_nodes_by_tag_http_info(request)
        return self._call_api(**http_info)

    def list_nodes_by_tag_invoker(self, request):
        http_info = self._list_nodes_by_tag_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_nodes_by_tag_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v2/{project_id}/nodes/resource-instances/filter",
            "request_type": request.__class__.__name__,
            "response_type": "ListNodesByTagResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))

        header_params = {}

        form_params = {}

        body = None
        if 'body' in local_var_params:
            body = local_var_params['body']
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_project_node_tags(self, request):
        r"""查询项目下节点已使用的标签-ListProjectNodeTags

        查询项目下节点已使用标签接口，用于获取指定项目中所有节点资源已绑定的标签，并按标签键聚合返回各键下出现过的取值集合。
        该接口适用于以下场景：控制台标签输入联想、查看项目内标签使用情况、配置标签策略前的标签盘点等。
        查询完成后，将返回标签键列表及每个键对应的取值去重集合。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListProjectNodeTags
        :type request: :class:`huaweicloudsdkaics.v2.ListProjectNodeTagsRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ListProjectNodeTagsResponse`
        """
        http_info = self._list_project_node_tags_http_info(request)
        return self._call_api(**http_info)

    def list_project_node_tags_invoker(self, request):
        http_info = self._list_project_node_tags_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_project_node_tags_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/nodes/tags",
            "request_type": request.__class__.__name__,
            "response_type": "ListProjectNodeTagsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'offset' in local_var_params:
            query_params.append(('offset', local_var_params['offset']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_node_types(self, request):
        r"""查询节点规格列表-ListNodeTypes

        查询指定项目下当前用户可见的节点规格列表，仅返回公有规格或白名单授权的规格。
        接口保障最终一致性。该接口为公开接口，需要用户Token鉴权。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListNodeTypes
        :type request: :class:`huaweicloudsdkaics.v2.ListNodeTypesRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ListNodeTypesResponse`
        """
        http_info = self._list_node_types_http_info(request)
        return self._call_api(**http_info)

    def list_node_types_invoker(self, request):
        http_info = self._list_node_types_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_node_types_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/node-types",
            "request_type": request.__class__.__name__,
            "response_type": "ListNodeTypesResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'status' in local_var_params:
            query_params.append(('status', local_var_params['status']))
        if 'arch' in local_var_params:
            query_params.append(('arch', local_var_params['arch']))
        if 'generation' in local_var_params:
            query_params.append(('generation', local_var_params['generation']))
        if 'marker' in local_var_params:
            query_params.append(('marker', local_var_params['marker']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_node_type(self, request):
        r"""查询节点规格详情-ShowNodeType

        查询指定节点规格的详细信息，仅返回当前用户有权限访问的规格。
        接口保障强一致性。该接口为公开接口，需要用户Token鉴权。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowNodeType
        :type request: :class:`huaweicloudsdkaics.v2.ShowNodeTypeRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ShowNodeTypeResponse`
        """
        http_info = self._show_node_type_http_info(request)
        return self._call_api(**http_info)

    def show_node_type_invoker(self, request):
        http_info = self._show_node_type_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_node_type_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/node-types/{node_type_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowNodeTypeResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'node_type_id' in local_var_params:
            path_params['node_type_id'] = local_var_params['node_type_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_operations(self, request):
        r"""查询operation列表-ListOperations

        查询operation列表接口，用于获取指定项目下所有操作记录的列表，支持按批量ID、操作类型、操作状态、资源ID等条件过滤。
        查询完成后，将返回满足条件的操作记录分页列表，每条记录包含操作类型、状态、时间及关联资源等信息。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListOperations
        :type request: :class:`huaweicloudsdkaics.v2.ListOperationsRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ListOperationsResponse`
        """
        http_info = self._list_operations_http_info(request)
        return self._call_api(**http_info)

    def list_operations_invoker(self, request):
        http_info = self._list_operations_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_operations_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/operations",
            "request_type": request.__class__.__name__,
            "response_type": "ListOperationsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'batch_id' in local_var_params:
            query_params.append(('batch_id', local_var_params['batch_id']))
        if 'operation_ids' in local_var_params:
            query_params.append(('operation_ids', local_var_params['operation_ids']))
            collection_formats['operation_ids'] = 'multi'
        if 'types' in local_var_params:
            query_params.append(('types', local_var_params['types']))
            collection_formats['types'] = 'multi'
        if 'status' in local_var_params:
            query_params.append(('status', local_var_params['status']))
            collection_formats['status'] = 'multi'
        if 'cluster_id' in local_var_params:
            query_params.append(('cluster_id', local_var_params['cluster_id']))
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'marker' in local_var_params:
            query_params.append(('marker', local_var_params['marker']))
        if 'node_ids' in local_var_params:
            query_params.append(('node_ids', local_var_params['node_ids']))
            collection_formats['node_ids'] = 'multi'
        if 'hypernode_ids' in local_var_params:
            query_params.append(('hypernode_ids', local_var_params['hypernode_ids']))
            collection_formats['hypernode_ids'] = 'multi'
        if 'resource_scope' in local_var_params:
            query_params.append(('resource_scope', local_var_params['resource_scope']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def show_operation(self, request):
        r"""查询operation详情-ShowOperation

        查询operation详情接口，用于获取指定操作记录的详细信息，包括操作类型、状态、创建时间、更新时间及关联的超节点/节点ID等。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ShowOperation
        :type request: :class:`huaweicloudsdkaics.v2.ShowOperationRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ShowOperationResponse`
        """
        http_info = self._show_operation_http_info(request)
        return self._call_api(**http_info)

    def show_operation_invoker(self, request):
        http_info = self._show_operation_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _show_operation_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/operations/{operation_id}",
            "request_type": request.__class__.__name__,
            "response_type": "ShowOperationResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'operation_id' in local_var_params:
            path_params['operation_id'] = local_var_params['operation_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def accept_scheduled_event(self, request):
        r"""接受并授权执行计划事件操作-AcceptScheduledEvent

        接受并授权执行计划事件接口，用于租户对处于待授权（inquiring）状态的计划事件进行确认授权，授权后事件将进入待执行（scheduled）状态等待系统自动执行。
        该接口适用于以下场景：租户在控制台确认计划事件、授权系统执行维护或重部署操作等。
        授权成功后返回200状态码。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for AcceptScheduledEvent
        :type request: :class:`huaweicloudsdkaics.v2.AcceptScheduledEventRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.AcceptScheduledEventResponse`
        """
        http_info = self._accept_scheduled_event_http_info(request)
        return self._call_api(**http_info)

    def accept_scheduled_event_invoker(self, request):
        http_info = self._accept_scheduled_event_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _accept_scheduled_event_http_info(cls, request):
        http_info = {
            "method": "POST",
            "resource_path": "/v2/{project_id}/scheduled-events/{scheduled_event_id}/accept",
            "request_type": request.__class__.__name__,
            "response_type": "AcceptScheduledEventResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}
        if 'scheduled_event_id' in local_var_params:
            path_params['scheduled_event_id'] = local_var_params['scheduled_event_id']

        query_params = []

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_scheduled_events(self, request):
        r"""查询计划事件列表-ListScheduledEvents

        查询计划事件列表接口，用于获取当前项目下租户可见的计划事件，支持按事件类型、状态、集群、超节点、节点等条件过滤，仅返回最近7天内的计划事件。
        该接口适用于以下场景：控制台查看计划事件进度、按节点或超节点筛选相关事件、事件授权与执行状态跟踪等。
        查询完成后，将返回计划事件列表及分页信息。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListScheduledEvents
        :type request: :class:`huaweicloudsdkaics.v2.ListScheduledEventsRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ListScheduledEventsResponse`
        """
        http_info = self._list_scheduled_events_http_info(request)
        return self._call_api(**http_info)

    def list_scheduled_events_invoker(self, request):
        http_info = self._list_scheduled_events_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_scheduled_events_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/scheduled-events",
            "request_type": request.__class__.__name__,
            "response_type": "ListScheduledEventsResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'id' in local_var_params:
            query_params.append(('id', local_var_params['id']))
        if 'type' in local_var_params:
            query_params.append(('type', local_var_params['type']))
            collection_formats['type'] = 'multi'
        if 'status' in local_var_params:
            query_params.append(('status', local_var_params['status']))
            collection_formats['status'] = 'multi'
        if 'cluster_id' in local_var_params:
            query_params.append(('cluster_id', local_var_params['cluster_id']))
        if 'hypernode_id' in local_var_params:
            query_params.append(('hypernode_id', local_var_params['hypernode_id']))
            collection_formats['hypernode_id'] = 'multi'
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'marker' in local_var_params:
            query_params.append(('marker', local_var_params['marker']))
        if 'node_id' in local_var_params:
            query_params.append(('node_id', local_var_params['node_id']))
            collection_formats['node_id'] = 'multi'

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

        http_info["cname"] = cname
        http_info["collection_formats"] = collection_formats
        http_info["path_params"] = path_params
        http_info["query_params"] = query_params
        http_info["header_params"] = header_params
        http_info["post_params"] = form_params
        http_info["body"] = body
        http_info["response_headers"] = response_headers

        return http_info

    def list_software(self, request):
        r"""列举软件-ListSoftware

        列举软件接口提供用户根据超节点类型族、软件类型和软件状态过滤获取软件信息的能力。适用于以下场景：用户需要升级昇腾软件配套时，可以根据自己的超节点类型族来获取可升级的软件版本信息。
        
        Please refer to HUAWEI cloud API Explorer for details.

        :param request: Request instance for ListSoftware
        :type request: :class:`huaweicloudsdkaics.v2.ListSoftwareRequest`
        :rtype: :class:`huaweicloudsdkaics.v2.ListSoftwareResponse`
        """
        http_info = self._list_software_http_info(request)
        return self._call_api(**http_info)

    def list_software_invoker(self, request):
        http_info = self._list_software_http_info(request)
        return SyncInvoker(self, http_info)

    @classmethod
    def _list_software_http_info(cls, request):
        http_info = {
            "method": "GET",
            "resource_path": "/v2/{project_id}/software",
            "request_type": request.__class__.__name__,
            "response_type": "ListSoftwareResponse"
            }

        local_var_params = {attr: getattr(request, attr) for attr in request.attribute_map if hasattr(request, attr)}

        cname = None

        collection_formats = {}

        path_params = {}

        query_params = []
        if 'limit' in local_var_params:
            query_params.append(('limit', local_var_params['limit']))
        if 'marker' in local_var_params:
            query_params.append(('marker', local_var_params['marker']))
        if 'software_type' in local_var_params:
            query_params.append(('software_type', local_var_params['software_type']))
        if 'family' in local_var_params:
            query_params.append(('family', local_var_params['family']))
        if 'status' in local_var_params:
            query_params.append(('status', local_var_params['status']))
        if 'version' in local_var_params:
            query_params.append(('version', local_var_params['version']))

        header_params = {}

        form_params = {}

        body = None
        if isinstance(request, SdkStreamRequest):
            body = request.get_file_stream()

        response_headers = []

        header_params['Content-Type'] = http_utils.select_header_content_type(
            ['application/json'])

        auth_settings = []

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
        :param header_params: Header parameters to be placed in the request header.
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
            request_type=request_type)
