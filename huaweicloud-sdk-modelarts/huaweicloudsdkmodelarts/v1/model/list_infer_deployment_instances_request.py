# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListInferDeploymentInstancesRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'service_id': 'str',
        'deployment_id': 'str',
        'status': 'list[str]',
        'limit': 'int',
        'offset': 'str',
        'instance_name': 'str'
    }

    attribute_map = {
        'service_id': 'service_id',
        'deployment_id': 'deployment_id',
        'status': 'status',
        'limit': 'limit',
        'offset': 'offset',
        'instance_name': 'instance_name'
    }

    def __init__(self, service_id=None, deployment_id=None, status=None, limit=None, offset=None, instance_name=None):
        r"""ListInferDeploymentInstancesRequest

        The model defined in huaweicloud sdk

        :param service_id: **参数解释：** 服务唯一id
        :type service_id: str
        :param deployment_id: **参数解释：** 服务部署id，可以为all
        :type deployment_id: str
        :param status: **参数解释：** 服务实例状态，一次支持多种状态筛选，多种状态以\&quot;,\&quot;连接，不能存在空格。默认不过滤。取值范围有4种RUNNING（运行中）、ERROR（错误）、INIT（初始化）、DELETED（已删除)。 **约束限制：** 不涉及。
        :type status: list[str]
        :param limit: **参数解释：** 指定每一页返回的最大条目数。 **约束限制：** 不涉及。 **取值范围：** [1,500] **默认取值：** 10。
        :type limit: int
        :param offset: **参数解释：** 分页列表的起始页。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 0。
        :type offset: str
        :param instance_name: **参数解释：** 服务实例名字。 **取值范围：** 不涉及。 **默认取值：** 不涉及。
        :type instance_name: str
        """
        
        

        self._service_id = None
        self._deployment_id = None
        self._status = None
        self._limit = None
        self._offset = None
        self._instance_name = None
        self.discriminator = None

        self.service_id = service_id
        self.deployment_id = deployment_id
        if status is not None:
            self.status = status
        if limit is not None:
            self.limit = limit
        if offset is not None:
            self.offset = offset
        if instance_name is not None:
            self.instance_name = instance_name

    @property
    def service_id(self):
        r"""Gets the service_id of this ListInferDeploymentInstancesRequest.

        **参数解释：** 服务唯一id

        :return: The service_id of this ListInferDeploymentInstancesRequest.
        :rtype: str
        """
        return self._service_id

    @service_id.setter
    def service_id(self, service_id):
        r"""Sets the service_id of this ListInferDeploymentInstancesRequest.

        **参数解释：** 服务唯一id

        :param service_id: The service_id of this ListInferDeploymentInstancesRequest.
        :type service_id: str
        """
        self._service_id = service_id

    @property
    def deployment_id(self):
        r"""Gets the deployment_id of this ListInferDeploymentInstancesRequest.

        **参数解释：** 服务部署id，可以为all

        :return: The deployment_id of this ListInferDeploymentInstancesRequest.
        :rtype: str
        """
        return self._deployment_id

    @deployment_id.setter
    def deployment_id(self, deployment_id):
        r"""Sets the deployment_id of this ListInferDeploymentInstancesRequest.

        **参数解释：** 服务部署id，可以为all

        :param deployment_id: The deployment_id of this ListInferDeploymentInstancesRequest.
        :type deployment_id: str
        """
        self._deployment_id = deployment_id

    @property
    def status(self):
        r"""Gets the status of this ListInferDeploymentInstancesRequest.

        **参数解释：** 服务实例状态，一次支持多种状态筛选，多种状态以\",\"连接，不能存在空格。默认不过滤。取值范围有4种RUNNING（运行中）、ERROR（错误）、INIT（初始化）、DELETED（已删除)。 **约束限制：** 不涉及。

        :return: The status of this ListInferDeploymentInstancesRequest.
        :rtype: list[str]
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ListInferDeploymentInstancesRequest.

        **参数解释：** 服务实例状态，一次支持多种状态筛选，多种状态以\",\"连接，不能存在空格。默认不过滤。取值范围有4种RUNNING（运行中）、ERROR（错误）、INIT（初始化）、DELETED（已删除)。 **约束限制：** 不涉及。

        :param status: The status of this ListInferDeploymentInstancesRequest.
        :type status: list[str]
        """
        self._status = status

    @property
    def limit(self):
        r"""Gets the limit of this ListInferDeploymentInstancesRequest.

        **参数解释：** 指定每一页返回的最大条目数。 **约束限制：** 不涉及。 **取值范围：** [1,500] **默认取值：** 10。

        :return: The limit of this ListInferDeploymentInstancesRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListInferDeploymentInstancesRequest.

        **参数解释：** 指定每一页返回的最大条目数。 **约束限制：** 不涉及。 **取值范围：** [1,500] **默认取值：** 10。

        :param limit: The limit of this ListInferDeploymentInstancesRequest.
        :type limit: int
        """
        self._limit = limit

    @property
    def offset(self):
        r"""Gets the offset of this ListInferDeploymentInstancesRequest.

        **参数解释：** 分页列表的起始页。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 0。

        :return: The offset of this ListInferDeploymentInstancesRequest.
        :rtype: str
        """
        return self._offset

    @offset.setter
    def offset(self, offset):
        r"""Sets the offset of this ListInferDeploymentInstancesRequest.

        **参数解释：** 分页列表的起始页。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 0。

        :param offset: The offset of this ListInferDeploymentInstancesRequest.
        :type offset: str
        """
        self._offset = offset

    @property
    def instance_name(self):
        r"""Gets the instance_name of this ListInferDeploymentInstancesRequest.

        **参数解释：** 服务实例名字。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :return: The instance_name of this ListInferDeploymentInstancesRequest.
        :rtype: str
        """
        return self._instance_name

    @instance_name.setter
    def instance_name(self, instance_name):
        r"""Sets the instance_name of this ListInferDeploymentInstancesRequest.

        **参数解释：** 服务实例名字。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :param instance_name: The instance_name of this ListInferDeploymentInstancesRequest.
        :type instance_name: str
        """
        self._instance_name = instance_name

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
        if not isinstance(other, ListInferDeploymentInstancesRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
