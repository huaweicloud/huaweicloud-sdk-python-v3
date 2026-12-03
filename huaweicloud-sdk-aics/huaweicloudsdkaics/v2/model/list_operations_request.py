# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListOperationsRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'batch_id': 'str',
        'operation_ids': 'list[str]',
        'types': 'list[str]',
        'status': 'list[str]',
        'cluster_id': 'str',
        'limit': 'int',
        'marker': 'str',
        'node_ids': 'list[str]',
        'hypernode_ids': 'list[str]',
        'resource_scope': 'str'
    }

    attribute_map = {
        'batch_id': 'batch_id',
        'operation_ids': 'operation_ids',
        'types': 'types',
        'status': 'status',
        'cluster_id': 'cluster_id',
        'limit': 'limit',
        'marker': 'marker',
        'node_ids': 'node_ids',
        'hypernode_ids': 'hypernode_ids',
        'resource_scope': 'resource_scope'
    }

    def __init__(self, batch_id=None, operation_ids=None, types=None, status=None, cluster_id=None, limit=None, marker=None, node_ids=None, hypernode_ids=None, resource_scope=None):
        r"""ListOperationsRequest

        The model defined in huaweicloud sdk

        :param batch_id: **参数解释**: 批量操作任务的ID，用于筛选同一批次提交的操作记录。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 
        :type batch_id: str
        :param operation_ids: **参数解释**: 操作记录ID列表。可从查询操作记录列表接口获取。 **约束限制**: 最多100个ID，多个ID以逗号分隔。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 
        :type operation_ids: list[str]
        :param types: **参数解释**: 操作类型列表，用于筛选指定类型的操作记录。 **约束限制**: 类型取值仅支持以下15种，多个类型以逗号分隔。 **取值范围**:  - hypernode_create：超节点创建。 - node_create：节点创建。 - hypernode_terminate：超节点删除。 - node_delete：节点删除。 - node_attach_volume：节点挂载数据盘。 - node_detach_volume：节点卸载数据盘。 - node_save_image：节点保存镜像。 - node_stop：节点关机。 - node_reboot：节点重启。 - node_redeploy：节点重部署。 - node_start：节点开机。 - node_reinstall：节点重装操作系统。 - node_reimage：节点切换操作系统。 - node_repair_acceptance：节点维修验收检查。 - resource_cleanup：租户退租资源清理。  **默认取值**: 不涉及。 
        :type types: list[str]
        :param status: **参数解释**: 操作状态列表，用于筛选指定状态的操作记录。 **约束限制**: 状态取值仅支持以下4种，多个状态以逗号分隔。 **取值范围**:  - pending：等待执行。 - running：执行中。 - success：成功完成。 - fail：失败。  **默认取值**: 不涉及。 
        :type status: list[str]
        :param cluster_id: **参数解释**: 集群唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 
        :type cluster_id: str
        :param limit: **参数解释**: 分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1~100。 **默认取值**: 20。 
        :type limit: int
        :param marker: **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 
        :type marker: str
        :param node_ids: **参数解释**: 节点ID列表，用于筛选指定节点的操作记录。可从查询节点列表接口获取。 **约束限制**: 最多100个ID，多个ID以逗号分隔。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 
        :type node_ids: list[str]
        :param hypernode_ids: **参数解释**: 超节点ID列表，用于筛选指定超节点的操作记录。可从查询超节点列表接口获取。 **约束限制**: 最多100个ID，多个ID以逗号分隔。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 
        :type hypernode_ids: list[str]
        :param resource_scope: **参数解释**: 操作所属资源页签，用于区分超节点自身页、超节点子节点页和节点管理页的操作。 **约束限制**: 不涉及。 **取值范围**: - HYPERNODE：超节点操作。 - HYPERNODE_NODE：超节点下的节点操作。 - NODE：单节点操作（非超节点下节点）。 **默认取值**: 不涉及。 
        :type resource_scope: str
        """
        
        

        self._batch_id = None
        self._operation_ids = None
        self._types = None
        self._status = None
        self._cluster_id = None
        self._limit = None
        self._marker = None
        self._node_ids = None
        self._hypernode_ids = None
        self._resource_scope = None
        self.discriminator = None

        if batch_id is not None:
            self.batch_id = batch_id
        if operation_ids is not None:
            self.operation_ids = operation_ids
        if types is not None:
            self.types = types
        if status is not None:
            self.status = status
        if cluster_id is not None:
            self.cluster_id = cluster_id
        if limit is not None:
            self.limit = limit
        if marker is not None:
            self.marker = marker
        if node_ids is not None:
            self.node_ids = node_ids
        if hypernode_ids is not None:
            self.hypernode_ids = hypernode_ids
        if resource_scope is not None:
            self.resource_scope = resource_scope

    @property
    def batch_id(self):
        r"""Gets the batch_id of this ListOperationsRequest.

        **参数解释**: 批量操作任务的ID，用于筛选同一批次提交的操作记录。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :return: The batch_id of this ListOperationsRequest.
        :rtype: str
        """
        return self._batch_id

    @batch_id.setter
    def batch_id(self, batch_id):
        r"""Sets the batch_id of this ListOperationsRequest.

        **参数解释**: 批量操作任务的ID，用于筛选同一批次提交的操作记录。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :param batch_id: The batch_id of this ListOperationsRequest.
        :type batch_id: str
        """
        self._batch_id = batch_id

    @property
    def operation_ids(self):
        r"""Gets the operation_ids of this ListOperationsRequest.

        **参数解释**: 操作记录ID列表。可从查询操作记录列表接口获取。 **约束限制**: 最多100个ID，多个ID以逗号分隔。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :return: The operation_ids of this ListOperationsRequest.
        :rtype: list[str]
        """
        return self._operation_ids

    @operation_ids.setter
    def operation_ids(self, operation_ids):
        r"""Sets the operation_ids of this ListOperationsRequest.

        **参数解释**: 操作记录ID列表。可从查询操作记录列表接口获取。 **约束限制**: 最多100个ID，多个ID以逗号分隔。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :param operation_ids: The operation_ids of this ListOperationsRequest.
        :type operation_ids: list[str]
        """
        self._operation_ids = operation_ids

    @property
    def types(self):
        r"""Gets the types of this ListOperationsRequest.

        **参数解释**: 操作类型列表，用于筛选指定类型的操作记录。 **约束限制**: 类型取值仅支持以下15种，多个类型以逗号分隔。 **取值范围**:  - hypernode_create：超节点创建。 - node_create：节点创建。 - hypernode_terminate：超节点删除。 - node_delete：节点删除。 - node_attach_volume：节点挂载数据盘。 - node_detach_volume：节点卸载数据盘。 - node_save_image：节点保存镜像。 - node_stop：节点关机。 - node_reboot：节点重启。 - node_redeploy：节点重部署。 - node_start：节点开机。 - node_reinstall：节点重装操作系统。 - node_reimage：节点切换操作系统。 - node_repair_acceptance：节点维修验收检查。 - resource_cleanup：租户退租资源清理。  **默认取值**: 不涉及。 

        :return: The types of this ListOperationsRequest.
        :rtype: list[str]
        """
        return self._types

    @types.setter
    def types(self, types):
        r"""Sets the types of this ListOperationsRequest.

        **参数解释**: 操作类型列表，用于筛选指定类型的操作记录。 **约束限制**: 类型取值仅支持以下15种，多个类型以逗号分隔。 **取值范围**:  - hypernode_create：超节点创建。 - node_create：节点创建。 - hypernode_terminate：超节点删除。 - node_delete：节点删除。 - node_attach_volume：节点挂载数据盘。 - node_detach_volume：节点卸载数据盘。 - node_save_image：节点保存镜像。 - node_stop：节点关机。 - node_reboot：节点重启。 - node_redeploy：节点重部署。 - node_start：节点开机。 - node_reinstall：节点重装操作系统。 - node_reimage：节点切换操作系统。 - node_repair_acceptance：节点维修验收检查。 - resource_cleanup：租户退租资源清理。  **默认取值**: 不涉及。 

        :param types: The types of this ListOperationsRequest.
        :type types: list[str]
        """
        self._types = types

    @property
    def status(self):
        r"""Gets the status of this ListOperationsRequest.

        **参数解释**: 操作状态列表，用于筛选指定状态的操作记录。 **约束限制**: 状态取值仅支持以下4种，多个状态以逗号分隔。 **取值范围**:  - pending：等待执行。 - running：执行中。 - success：成功完成。 - fail：失败。  **默认取值**: 不涉及。 

        :return: The status of this ListOperationsRequest.
        :rtype: list[str]
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ListOperationsRequest.

        **参数解释**: 操作状态列表，用于筛选指定状态的操作记录。 **约束限制**: 状态取值仅支持以下4种，多个状态以逗号分隔。 **取值范围**:  - pending：等待执行。 - running：执行中。 - success：成功完成。 - fail：失败。  **默认取值**: 不涉及。 

        :param status: The status of this ListOperationsRequest.
        :type status: list[str]
        """
        self._status = status

    @property
    def cluster_id(self):
        r"""Gets the cluster_id of this ListOperationsRequest.

        **参数解释**: 集群唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :return: The cluster_id of this ListOperationsRequest.
        :rtype: str
        """
        return self._cluster_id

    @cluster_id.setter
    def cluster_id(self, cluster_id):
        r"""Sets the cluster_id of this ListOperationsRequest.

        **参数解释**: 集群唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :param cluster_id: The cluster_id of this ListOperationsRequest.
        :type cluster_id: str
        """
        self._cluster_id = cluster_id

    @property
    def limit(self):
        r"""Gets the limit of this ListOperationsRequest.

        **参数解释**: 分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1~100。 **默认取值**: 20。 

        :return: The limit of this ListOperationsRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListOperationsRequest.

        **参数解释**: 分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1~100。 **默认取值**: 20。 

        :param limit: The limit of this ListOperationsRequest.
        :type limit: int
        """
        self._limit = limit

    @property
    def marker(self):
        r"""Gets the marker of this ListOperationsRequest.

        **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :return: The marker of this ListOperationsRequest.
        :rtype: str
        """
        return self._marker

    @marker.setter
    def marker(self, marker):
        r"""Sets the marker of this ListOperationsRequest.

        **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :param marker: The marker of this ListOperationsRequest.
        :type marker: str
        """
        self._marker = marker

    @property
    def node_ids(self):
        r"""Gets the node_ids of this ListOperationsRequest.

        **参数解释**: 节点ID列表，用于筛选指定节点的操作记录。可从查询节点列表接口获取。 **约束限制**: 最多100个ID，多个ID以逗号分隔。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :return: The node_ids of this ListOperationsRequest.
        :rtype: list[str]
        """
        return self._node_ids

    @node_ids.setter
    def node_ids(self, node_ids):
        r"""Sets the node_ids of this ListOperationsRequest.

        **参数解释**: 节点ID列表，用于筛选指定节点的操作记录。可从查询节点列表接口获取。 **约束限制**: 最多100个ID，多个ID以逗号分隔。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :param node_ids: The node_ids of this ListOperationsRequest.
        :type node_ids: list[str]
        """
        self._node_ids = node_ids

    @property
    def hypernode_ids(self):
        r"""Gets the hypernode_ids of this ListOperationsRequest.

        **参数解释**: 超节点ID列表，用于筛选指定超节点的操作记录。可从查询超节点列表接口获取。 **约束限制**: 最多100个ID，多个ID以逗号分隔。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :return: The hypernode_ids of this ListOperationsRequest.
        :rtype: list[str]
        """
        return self._hypernode_ids

    @hypernode_ids.setter
    def hypernode_ids(self, hypernode_ids):
        r"""Sets the hypernode_ids of this ListOperationsRequest.

        **参数解释**: 超节点ID列表，用于筛选指定超节点的操作记录。可从查询超节点列表接口获取。 **约束限制**: 最多100个ID，多个ID以逗号分隔。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :param hypernode_ids: The hypernode_ids of this ListOperationsRequest.
        :type hypernode_ids: list[str]
        """
        self._hypernode_ids = hypernode_ids

    @property
    def resource_scope(self):
        r"""Gets the resource_scope of this ListOperationsRequest.

        **参数解释**: 操作所属资源页签，用于区分超节点自身页、超节点子节点页和节点管理页的操作。 **约束限制**: 不涉及。 **取值范围**: - HYPERNODE：超节点操作。 - HYPERNODE_NODE：超节点下的节点操作。 - NODE：单节点操作（非超节点下节点）。 **默认取值**: 不涉及。 

        :return: The resource_scope of this ListOperationsRequest.
        :rtype: str
        """
        return self._resource_scope

    @resource_scope.setter
    def resource_scope(self, resource_scope):
        r"""Sets the resource_scope of this ListOperationsRequest.

        **参数解释**: 操作所属资源页签，用于区分超节点自身页、超节点子节点页和节点管理页的操作。 **约束限制**: 不涉及。 **取值范围**: - HYPERNODE：超节点操作。 - HYPERNODE_NODE：超节点下的节点操作。 - NODE：单节点操作（非超节点下节点）。 **默认取值**: 不涉及。 

        :param resource_scope: The resource_scope of this ListOperationsRequest.
        :type resource_scope: str
        """
        self._resource_scope = resource_scope

    def to_dict(self):
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, ListOperationsRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
