# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class DeleteInferDeploymentPodRequest:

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
        'deployment_name': 'str',
        'instance_name': 'str',
        'name': 'str',
        'force': 'bool'
    }

    attribute_map = {
        'service_id': 'service_id',
        'deployment_name': 'deployment_name',
        'instance_name': 'instance_name',
        'name': 'name',
        'force': 'force'
    }

    def __init__(self, service_id=None, deployment_name=None, instance_name=None, name=None, force=None):
        r"""DeleteInferDeploymentPodRequest

        The model defined in huaweicloud sdk

        :param service_id: **参数解释：** 服务ID，在[创建服务](CreateInferService.xml)时即可在返回体中获取，也可通过[查询服务列表](ListInferServices.xml)获取当前用户拥有的服务，其中id字段即为服务ID。 **约束限制：** 不涉及。 **取值范围：** 服务ID。 **默认取值：** 不涉及。
        :type service_id: str
        :param deployment_name: **参数解释：** \&quot;infer-\&quot;+部署id，在创建部署时即可在返回体中获取，也可通过查询服务部署列表获取当前用户拥有的部署，其id字段即为部署id。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。
        :type deployment_name: str
        :param instance_name: **参数解释：** 服务实例名字，可以为all，为all时去查询所有的服务实例。 **约束限制：** 不涉及。 **取值范围：** 服务实例名字。 **默认取值：** 不涉及。
        :type instance_name: str
        :param name: **参数解释：** 服务实例pod名字，可以为all，为all时去查询所有的服务实例。 **约束限制：** 不涉及。 **取值范围：** 服务实例名字。 **默认取值：** 不涉及。
        :type name: str
        :param force: **参数解释：** 是否强制删除。 **约束限制：** 不涉及。 **取值范围：** - true：是，强制删除 - false：否，不强制删除 **默认取值：** false。
        :type force: bool
        """
        
        

        self._service_id = None
        self._deployment_name = None
        self._instance_name = None
        self._name = None
        self._force = None
        self.discriminator = None

        self.service_id = service_id
        self.deployment_name = deployment_name
        self.instance_name = instance_name
        self.name = name
        if force is not None:
            self.force = force

    @property
    def service_id(self):
        r"""Gets the service_id of this DeleteInferDeploymentPodRequest.

        **参数解释：** 服务ID，在[创建服务](CreateInferService.xml)时即可在返回体中获取，也可通过[查询服务列表](ListInferServices.xml)获取当前用户拥有的服务，其中id字段即为服务ID。 **约束限制：** 不涉及。 **取值范围：** 服务ID。 **默认取值：** 不涉及。

        :return: The service_id of this DeleteInferDeploymentPodRequest.
        :rtype: str
        """
        return self._service_id

    @service_id.setter
    def service_id(self, service_id):
        r"""Sets the service_id of this DeleteInferDeploymentPodRequest.

        **参数解释：** 服务ID，在[创建服务](CreateInferService.xml)时即可在返回体中获取，也可通过[查询服务列表](ListInferServices.xml)获取当前用户拥有的服务，其中id字段即为服务ID。 **约束限制：** 不涉及。 **取值范围：** 服务ID。 **默认取值：** 不涉及。

        :param service_id: The service_id of this DeleteInferDeploymentPodRequest.
        :type service_id: str
        """
        self._service_id = service_id

    @property
    def deployment_name(self):
        r"""Gets the deployment_name of this DeleteInferDeploymentPodRequest.

        **参数解释：** \"infer-\"+部署id，在创建部署时即可在返回体中获取，也可通过查询服务部署列表获取当前用户拥有的部署，其id字段即为部署id。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :return: The deployment_name of this DeleteInferDeploymentPodRequest.
        :rtype: str
        """
        return self._deployment_name

    @deployment_name.setter
    def deployment_name(self, deployment_name):
        r"""Sets the deployment_name of this DeleteInferDeploymentPodRequest.

        **参数解释：** \"infer-\"+部署id，在创建部署时即可在返回体中获取，也可通过查询服务部署列表获取当前用户拥有的部署，其id字段即为部署id。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :param deployment_name: The deployment_name of this DeleteInferDeploymentPodRequest.
        :type deployment_name: str
        """
        self._deployment_name = deployment_name

    @property
    def instance_name(self):
        r"""Gets the instance_name of this DeleteInferDeploymentPodRequest.

        **参数解释：** 服务实例名字，可以为all，为all时去查询所有的服务实例。 **约束限制：** 不涉及。 **取值范围：** 服务实例名字。 **默认取值：** 不涉及。

        :return: The instance_name of this DeleteInferDeploymentPodRequest.
        :rtype: str
        """
        return self._instance_name

    @instance_name.setter
    def instance_name(self, instance_name):
        r"""Sets the instance_name of this DeleteInferDeploymentPodRequest.

        **参数解释：** 服务实例名字，可以为all，为all时去查询所有的服务实例。 **约束限制：** 不涉及。 **取值范围：** 服务实例名字。 **默认取值：** 不涉及。

        :param instance_name: The instance_name of this DeleteInferDeploymentPodRequest.
        :type instance_name: str
        """
        self._instance_name = instance_name

    @property
    def name(self):
        r"""Gets the name of this DeleteInferDeploymentPodRequest.

        **参数解释：** 服务实例pod名字，可以为all，为all时去查询所有的服务实例。 **约束限制：** 不涉及。 **取值范围：** 服务实例名字。 **默认取值：** 不涉及。

        :return: The name of this DeleteInferDeploymentPodRequest.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this DeleteInferDeploymentPodRequest.

        **参数解释：** 服务实例pod名字，可以为all，为all时去查询所有的服务实例。 **约束限制：** 不涉及。 **取值范围：** 服务实例名字。 **默认取值：** 不涉及。

        :param name: The name of this DeleteInferDeploymentPodRequest.
        :type name: str
        """
        self._name = name

    @property
    def force(self):
        r"""Gets the force of this DeleteInferDeploymentPodRequest.

        **参数解释：** 是否强制删除。 **约束限制：** 不涉及。 **取值范围：** - true：是，强制删除 - false：否，不强制删除 **默认取值：** false。

        :return: The force of this DeleteInferDeploymentPodRequest.
        :rtype: bool
        """
        return self._force

    @force.setter
    def force(self, force):
        r"""Sets the force of this DeleteInferDeploymentPodRequest.

        **参数解释：** 是否强制删除。 **约束限制：** 不涉及。 **取值范围：** - true：是，强制删除 - false：否，不强制删除 **默认取值：** false。

        :param force: The force of this DeleteInferDeploymentPodRequest.
        :type force: bool
        """
        self._force = force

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
        if not isinstance(other, DeleteInferDeploymentPodRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
