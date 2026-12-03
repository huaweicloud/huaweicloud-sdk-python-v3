# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowOperationResponse(SdkResponse):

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
        'id': 'str',
        'status': 'str',
        'type': 'str',
        'created_at': 'datetime',
        'updated_at': 'datetime',
        'hypernode_id': 'str',
        'node_id': 'str',
        'cluster_id': 'str',
        'error': 'OperationError'
    }

    attribute_map = {
        'batch_id': 'batch_id',
        'id': 'id',
        'status': 'status',
        'type': 'type',
        'created_at': 'created_at',
        'updated_at': 'updated_at',
        'hypernode_id': 'hypernode_id',
        'node_id': 'node_id',
        'cluster_id': 'cluster_id',
        'error': 'error'
    }

    def __init__(self, batch_id=None, id=None, status=None, type=None, created_at=None, updated_at=None, hypernode_id=None, node_id=None, cluster_id=None, error=None):
        r"""ShowOperationResponse

        The model defined in huaweicloud sdk

        :param batch_id: **参数解释**: 批量操作任务的ID，同一批次提交的操作共享此ID。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 
        :type batch_id: str
        :param id: **参数解释**: 操作记录唯一标识。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 
        :type id: str
        :param status: **参数解释**: 操作状态。 **取值范围**:  - pending：等待执行。 - running：执行中。 - success：成功完成。 - fail：失败。 
        :type status: str
        :param type: **参数解释**: 操作类型。 **取值范围**:  - hypernode_create：超节点创建。 - node_create：节点创建。 - hypernode_terminate：超节点删除。 - node_delete：节点删除。 - node_attach_volume：节点挂载数据盘。 - node_detach_volume：节点卸载数据盘。 - node_save_image：节点保存镜像。 - node_stop：节点关机。 - node_reboot：节点重启。 - node_redeploy：节点重部署。 - node_start：节点开机。 - node_reinstall：节点重装操作系统。 - node_reimage：节点切换操作系统。 - node_repair_acceptance：节点维修验收检查。 - resource_cleanup：租户退租资源清理。 
        :type type: str
        :param created_at: **参数解释**: 操作记录创建时间。 **取值范围**: 不涉及。 
        :type created_at: datetime
        :param updated_at: **参数解释**: 操作记录更新时间，操作成功或失败时更新。 **取值范围**: 不涉及。 
        :type updated_at: datetime
        :param hypernode_id: **参数解释**: 操作所属超节点ID。可从查询超节点列表接口获取。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 
        :type hypernode_id: str
        :param node_id: **参数解释**: 操作所属节点ID。可从查询节点列表接口获取。超节点级别操作(如创建超节点、删除超节点)时该值为\&quot;all_nodes\&quot;。 **取值范围**: 不涉及。 
        :type node_id: str
        :param cluster_id: **参数解释**: 操作所属集群ID。可从查询集群列表接口获取。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 
        :type cluster_id: str
        :param error: 
        :type error: :class:`huaweicloudsdkaics.v2.OperationError`
        """
        
        super().__init__()

        self._batch_id = None
        self._id = None
        self._status = None
        self._type = None
        self._created_at = None
        self._updated_at = None
        self._hypernode_id = None
        self._node_id = None
        self._cluster_id = None
        self._error = None
        self.discriminator = None

        if batch_id is not None:
            self.batch_id = batch_id
        if id is not None:
            self.id = id
        if status is not None:
            self.status = status
        if type is not None:
            self.type = type
        if created_at is not None:
            self.created_at = created_at
        if updated_at is not None:
            self.updated_at = updated_at
        if hypernode_id is not None:
            self.hypernode_id = hypernode_id
        if node_id is not None:
            self.node_id = node_id
        if cluster_id is not None:
            self.cluster_id = cluster_id
        if error is not None:
            self.error = error

    @property
    def batch_id(self):
        r"""Gets the batch_id of this ShowOperationResponse.

        **参数解释**: 批量操作任务的ID，同一批次提交的操作共享此ID。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :return: The batch_id of this ShowOperationResponse.
        :rtype: str
        """
        return self._batch_id

    @batch_id.setter
    def batch_id(self, batch_id):
        r"""Sets the batch_id of this ShowOperationResponse.

        **参数解释**: 批量操作任务的ID，同一批次提交的操作共享此ID。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :param batch_id: The batch_id of this ShowOperationResponse.
        :type batch_id: str
        """
        self._batch_id = batch_id

    @property
    def id(self):
        r"""Gets the id of this ShowOperationResponse.

        **参数解释**: 操作记录唯一标识。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :return: The id of this ShowOperationResponse.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this ShowOperationResponse.

        **参数解释**: 操作记录唯一标识。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :param id: The id of this ShowOperationResponse.
        :type id: str
        """
        self._id = id

    @property
    def status(self):
        r"""Gets the status of this ShowOperationResponse.

        **参数解释**: 操作状态。 **取值范围**:  - pending：等待执行。 - running：执行中。 - success：成功完成。 - fail：失败。 

        :return: The status of this ShowOperationResponse.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ShowOperationResponse.

        **参数解释**: 操作状态。 **取值范围**:  - pending：等待执行。 - running：执行中。 - success：成功完成。 - fail：失败。 

        :param status: The status of this ShowOperationResponse.
        :type status: str
        """
        self._status = status

    @property
    def type(self):
        r"""Gets the type of this ShowOperationResponse.

        **参数解释**: 操作类型。 **取值范围**:  - hypernode_create：超节点创建。 - node_create：节点创建。 - hypernode_terminate：超节点删除。 - node_delete：节点删除。 - node_attach_volume：节点挂载数据盘。 - node_detach_volume：节点卸载数据盘。 - node_save_image：节点保存镜像。 - node_stop：节点关机。 - node_reboot：节点重启。 - node_redeploy：节点重部署。 - node_start：节点开机。 - node_reinstall：节点重装操作系统。 - node_reimage：节点切换操作系统。 - node_repair_acceptance：节点维修验收检查。 - resource_cleanup：租户退租资源清理。 

        :return: The type of this ShowOperationResponse.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this ShowOperationResponse.

        **参数解释**: 操作类型。 **取值范围**:  - hypernode_create：超节点创建。 - node_create：节点创建。 - hypernode_terminate：超节点删除。 - node_delete：节点删除。 - node_attach_volume：节点挂载数据盘。 - node_detach_volume：节点卸载数据盘。 - node_save_image：节点保存镜像。 - node_stop：节点关机。 - node_reboot：节点重启。 - node_redeploy：节点重部署。 - node_start：节点开机。 - node_reinstall：节点重装操作系统。 - node_reimage：节点切换操作系统。 - node_repair_acceptance：节点维修验收检查。 - resource_cleanup：租户退租资源清理。 

        :param type: The type of this ShowOperationResponse.
        :type type: str
        """
        self._type = type

    @property
    def created_at(self):
        r"""Gets the created_at of this ShowOperationResponse.

        **参数解释**: 操作记录创建时间。 **取值范围**: 不涉及。 

        :return: The created_at of this ShowOperationResponse.
        :rtype: datetime
        """
        return self._created_at

    @created_at.setter
    def created_at(self, created_at):
        r"""Sets the created_at of this ShowOperationResponse.

        **参数解释**: 操作记录创建时间。 **取值范围**: 不涉及。 

        :param created_at: The created_at of this ShowOperationResponse.
        :type created_at: datetime
        """
        self._created_at = created_at

    @property
    def updated_at(self):
        r"""Gets the updated_at of this ShowOperationResponse.

        **参数解释**: 操作记录更新时间，操作成功或失败时更新。 **取值范围**: 不涉及。 

        :return: The updated_at of this ShowOperationResponse.
        :rtype: datetime
        """
        return self._updated_at

    @updated_at.setter
    def updated_at(self, updated_at):
        r"""Sets the updated_at of this ShowOperationResponse.

        **参数解释**: 操作记录更新时间，操作成功或失败时更新。 **取值范围**: 不涉及。 

        :param updated_at: The updated_at of this ShowOperationResponse.
        :type updated_at: datetime
        """
        self._updated_at = updated_at

    @property
    def hypernode_id(self):
        r"""Gets the hypernode_id of this ShowOperationResponse.

        **参数解释**: 操作所属超节点ID。可从查询超节点列表接口获取。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :return: The hypernode_id of this ShowOperationResponse.
        :rtype: str
        """
        return self._hypernode_id

    @hypernode_id.setter
    def hypernode_id(self, hypernode_id):
        r"""Sets the hypernode_id of this ShowOperationResponse.

        **参数解释**: 操作所属超节点ID。可从查询超节点列表接口获取。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :param hypernode_id: The hypernode_id of this ShowOperationResponse.
        :type hypernode_id: str
        """
        self._hypernode_id = hypernode_id

    @property
    def node_id(self):
        r"""Gets the node_id of this ShowOperationResponse.

        **参数解释**: 操作所属节点ID。可从查询节点列表接口获取。超节点级别操作(如创建超节点、删除超节点)时该值为\"all_nodes\"。 **取值范围**: 不涉及。 

        :return: The node_id of this ShowOperationResponse.
        :rtype: str
        """
        return self._node_id

    @node_id.setter
    def node_id(self, node_id):
        r"""Sets the node_id of this ShowOperationResponse.

        **参数解释**: 操作所属节点ID。可从查询节点列表接口获取。超节点级别操作(如创建超节点、删除超节点)时该值为\"all_nodes\"。 **取值范围**: 不涉及。 

        :param node_id: The node_id of this ShowOperationResponse.
        :type node_id: str
        """
        self._node_id = node_id

    @property
    def cluster_id(self):
        r"""Gets the cluster_id of this ShowOperationResponse.

        **参数解释**: 操作所属集群ID。可从查询集群列表接口获取。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :return: The cluster_id of this ShowOperationResponse.
        :rtype: str
        """
        return self._cluster_id

    @cluster_id.setter
    def cluster_id(self, cluster_id):
        r"""Sets the cluster_id of this ShowOperationResponse.

        **参数解释**: 操作所属集群ID。可从查询集群列表接口获取。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 

        :param cluster_id: The cluster_id of this ShowOperationResponse.
        :type cluster_id: str
        """
        self._cluster_id = cluster_id

    @property
    def error(self):
        r"""Gets the error of this ShowOperationResponse.

        :return: The error of this ShowOperationResponse.
        :rtype: :class:`huaweicloudsdkaics.v2.OperationError`
        """
        return self._error

    @error.setter
    def error(self, error):
        r"""Sets the error of this ShowOperationResponse.

        :param error: The error of this ShowOperationResponse.
        :type error: :class:`huaweicloudsdkaics.v2.OperationError`
        """
        self._error = error

    def to_dict(self):
        import warnings
        warnings.warn("ShowOperationResponse.to_dict() is deprecated and no longer maintained, "
                      "use to_json_object() to get the response content.", DeprecationWarning)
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
        if not isinstance(other, ShowOperationResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
