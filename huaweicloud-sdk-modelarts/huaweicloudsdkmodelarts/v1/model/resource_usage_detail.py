# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ResourceUsageDetail:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'deployment_name': 'str',
        'deployment_id': 'str',
        'pool_id': 'str',
        'pool_name': 'str',
        'status': 'str',
        'resources': 'ResourceSummary'
    }

    attribute_map = {
        'deployment_name': 'deployment_name',
        'deployment_id': 'deployment_id',
        'pool_id': 'pool_id',
        'pool_name': 'pool_name',
        'status': 'status',
        'resources': 'resources'
    }

    def __init__(self, deployment_name=None, deployment_id=None, pool_id=None, pool_name=None, status=None, resources=None):
        r"""ResourceUsageDetail

        The model defined in huaweicloud sdk

        :param deployment_name: **参数解释：** 部署名称。 **取值范围：** 不涉及。
        :type deployment_name: str
        :param deployment_id: **参数解释：** 部署ID。 **取值范围：** 不涉及。
        :type deployment_id: str
        :param pool_id: **参数解释：** 资源池ID。 **取值范围：** 不涉及。
        :type pool_id: str
        :param pool_name: **参数解释：** 资源池名称。 **取值范围：** 不涉及。
        :type pool_name: str
        :param status: **参数解释：** 部署状态。 **取值范围：** - DEPLOYING：部署中。 - FAILED：失败。 - STOPPED：停止。 - RUNNING：运行中。 - DELETING：删除中。 - STOPPING：停止中。 - CONCERNING：告警。 - UPGRADING：升级中。 - ERROR：异常。 - INTERRUPTING：中断中。
        :type status: str
        :param resources: 
        :type resources: :class:`huaweicloudsdkmodelarts.v1.ResourceSummary`
        """
        
        

        self._deployment_name = None
        self._deployment_id = None
        self._pool_id = None
        self._pool_name = None
        self._status = None
        self._resources = None
        self.discriminator = None

        if deployment_name is not None:
            self.deployment_name = deployment_name
        if deployment_id is not None:
            self.deployment_id = deployment_id
        if pool_id is not None:
            self.pool_id = pool_id
        if pool_name is not None:
            self.pool_name = pool_name
        if status is not None:
            self.status = status
        if resources is not None:
            self.resources = resources

    @property
    def deployment_name(self):
        r"""Gets the deployment_name of this ResourceUsageDetail.

        **参数解释：** 部署名称。 **取值范围：** 不涉及。

        :return: The deployment_name of this ResourceUsageDetail.
        :rtype: str
        """
        return self._deployment_name

    @deployment_name.setter
    def deployment_name(self, deployment_name):
        r"""Sets the deployment_name of this ResourceUsageDetail.

        **参数解释：** 部署名称。 **取值范围：** 不涉及。

        :param deployment_name: The deployment_name of this ResourceUsageDetail.
        :type deployment_name: str
        """
        self._deployment_name = deployment_name

    @property
    def deployment_id(self):
        r"""Gets the deployment_id of this ResourceUsageDetail.

        **参数解释：** 部署ID。 **取值范围：** 不涉及。

        :return: The deployment_id of this ResourceUsageDetail.
        :rtype: str
        """
        return self._deployment_id

    @deployment_id.setter
    def deployment_id(self, deployment_id):
        r"""Sets the deployment_id of this ResourceUsageDetail.

        **参数解释：** 部署ID。 **取值范围：** 不涉及。

        :param deployment_id: The deployment_id of this ResourceUsageDetail.
        :type deployment_id: str
        """
        self._deployment_id = deployment_id

    @property
    def pool_id(self):
        r"""Gets the pool_id of this ResourceUsageDetail.

        **参数解释：** 资源池ID。 **取值范围：** 不涉及。

        :return: The pool_id of this ResourceUsageDetail.
        :rtype: str
        """
        return self._pool_id

    @pool_id.setter
    def pool_id(self, pool_id):
        r"""Sets the pool_id of this ResourceUsageDetail.

        **参数解释：** 资源池ID。 **取值范围：** 不涉及。

        :param pool_id: The pool_id of this ResourceUsageDetail.
        :type pool_id: str
        """
        self._pool_id = pool_id

    @property
    def pool_name(self):
        r"""Gets the pool_name of this ResourceUsageDetail.

        **参数解释：** 资源池名称。 **取值范围：** 不涉及。

        :return: The pool_name of this ResourceUsageDetail.
        :rtype: str
        """
        return self._pool_name

    @pool_name.setter
    def pool_name(self, pool_name):
        r"""Sets the pool_name of this ResourceUsageDetail.

        **参数解释：** 资源池名称。 **取值范围：** 不涉及。

        :param pool_name: The pool_name of this ResourceUsageDetail.
        :type pool_name: str
        """
        self._pool_name = pool_name

    @property
    def status(self):
        r"""Gets the status of this ResourceUsageDetail.

        **参数解释：** 部署状态。 **取值范围：** - DEPLOYING：部署中。 - FAILED：失败。 - STOPPED：停止。 - RUNNING：运行中。 - DELETING：删除中。 - STOPPING：停止中。 - CONCERNING：告警。 - UPGRADING：升级中。 - ERROR：异常。 - INTERRUPTING：中断中。

        :return: The status of this ResourceUsageDetail.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ResourceUsageDetail.

        **参数解释：** 部署状态。 **取值范围：** - DEPLOYING：部署中。 - FAILED：失败。 - STOPPED：停止。 - RUNNING：运行中。 - DELETING：删除中。 - STOPPING：停止中。 - CONCERNING：告警。 - UPGRADING：升级中。 - ERROR：异常。 - INTERRUPTING：中断中。

        :param status: The status of this ResourceUsageDetail.
        :type status: str
        """
        self._status = status

    @property
    def resources(self):
        r"""Gets the resources of this ResourceUsageDetail.

        :return: The resources of this ResourceUsageDetail.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.ResourceSummary`
        """
        return self._resources

    @resources.setter
    def resources(self, resources):
        r"""Sets the resources of this ResourceUsageDetail.

        :param resources: The resources of this ResourceUsageDetail.
        :type resources: :class:`huaweicloudsdkmodelarts.v1.ResourceSummary`
        """
        self._resources = resources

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
        if not isinstance(other, ResourceUsageDetail):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
