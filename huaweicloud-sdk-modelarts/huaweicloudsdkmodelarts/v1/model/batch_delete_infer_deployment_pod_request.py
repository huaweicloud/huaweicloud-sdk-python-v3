# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class BatchDeleteInferDeploymentPodRequest:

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
        'body': 'BatchDeletePodRequestBody'
    }

    attribute_map = {
        'service_id': 'service_id',
        'deployment_name': 'deployment_name',
        'instance_name': 'instance_name',
        'body': 'body'
    }

    def __init__(self, service_id=None, deployment_name=None, instance_name=None, body=None):
        r"""BatchDeleteInferDeploymentPodRequest

        The model defined in huaweicloud sdk

        :param service_id: **参数解释：** 服务ID，在[创建服务](CreateInferService.xml)时即可在返回体中获取，也可通过[查询服务列表](ListInferServices.xml)获取当前用户拥有的服务，其中id字段即为服务ID。 **约束限制：** 不涉及。 **取值范围：** 服务ID。 **默认取值：** 不涉及。
        :type service_id: str
        :param deployment_name: **参数解释：** \&quot;infer-\&quot;+部署id，在创建部署时即可在返回体中获取，也可通过查询服务部署列表获取当前用户拥有的部署，其id字段即为部署id。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。
        :type deployment_name: str
        :param instance_name: **参数解释：** 服务实例名字，可以为all，为all时去查询所有的服务实例。 **约束限制：** 不涉及。 **取值范围：** 服务实例名字。 **默认取值：** 不涉及。
        :type instance_name: str
        :param body: Body of the BatchDeleteInferDeploymentPodRequest
        :type body: :class:`huaweicloudsdkmodelarts.v1.BatchDeletePodRequestBody`
        """
        
        

        self._service_id = None
        self._deployment_name = None
        self._instance_name = None
        self._body = None
        self.discriminator = None

        self.service_id = service_id
        self.deployment_name = deployment_name
        self.instance_name = instance_name
        if body is not None:
            self.body = body

    @property
    def service_id(self):
        r"""Gets the service_id of this BatchDeleteInferDeploymentPodRequest.

        **参数解释：** 服务ID，在[创建服务](CreateInferService.xml)时即可在返回体中获取，也可通过[查询服务列表](ListInferServices.xml)获取当前用户拥有的服务，其中id字段即为服务ID。 **约束限制：** 不涉及。 **取值范围：** 服务ID。 **默认取值：** 不涉及。

        :return: The service_id of this BatchDeleteInferDeploymentPodRequest.
        :rtype: str
        """
        return self._service_id

    @service_id.setter
    def service_id(self, service_id):
        r"""Sets the service_id of this BatchDeleteInferDeploymentPodRequest.

        **参数解释：** 服务ID，在[创建服务](CreateInferService.xml)时即可在返回体中获取，也可通过[查询服务列表](ListInferServices.xml)获取当前用户拥有的服务，其中id字段即为服务ID。 **约束限制：** 不涉及。 **取值范围：** 服务ID。 **默认取值：** 不涉及。

        :param service_id: The service_id of this BatchDeleteInferDeploymentPodRequest.
        :type service_id: str
        """
        self._service_id = service_id

    @property
    def deployment_name(self):
        r"""Gets the deployment_name of this BatchDeleteInferDeploymentPodRequest.

        **参数解释：** \"infer-\"+部署id，在创建部署时即可在返回体中获取，也可通过查询服务部署列表获取当前用户拥有的部署，其id字段即为部署id。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :return: The deployment_name of this BatchDeleteInferDeploymentPodRequest.
        :rtype: str
        """
        return self._deployment_name

    @deployment_name.setter
    def deployment_name(self, deployment_name):
        r"""Sets the deployment_name of this BatchDeleteInferDeploymentPodRequest.

        **参数解释：** \"infer-\"+部署id，在创建部署时即可在返回体中获取，也可通过查询服务部署列表获取当前用户拥有的部署，其id字段即为部署id。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :param deployment_name: The deployment_name of this BatchDeleteInferDeploymentPodRequest.
        :type deployment_name: str
        """
        self._deployment_name = deployment_name

    @property
    def instance_name(self):
        r"""Gets the instance_name of this BatchDeleteInferDeploymentPodRequest.

        **参数解释：** 服务实例名字，可以为all，为all时去查询所有的服务实例。 **约束限制：** 不涉及。 **取值范围：** 服务实例名字。 **默认取值：** 不涉及。

        :return: The instance_name of this BatchDeleteInferDeploymentPodRequest.
        :rtype: str
        """
        return self._instance_name

    @instance_name.setter
    def instance_name(self, instance_name):
        r"""Sets the instance_name of this BatchDeleteInferDeploymentPodRequest.

        **参数解释：** 服务实例名字，可以为all，为all时去查询所有的服务实例。 **约束限制：** 不涉及。 **取值范围：** 服务实例名字。 **默认取值：** 不涉及。

        :param instance_name: The instance_name of this BatchDeleteInferDeploymentPodRequest.
        :type instance_name: str
        """
        self._instance_name = instance_name

    @property
    def body(self):
        r"""Gets the body of this BatchDeleteInferDeploymentPodRequest.

        :return: The body of this BatchDeleteInferDeploymentPodRequest.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.BatchDeletePodRequestBody`
        """
        return self._body

    @body.setter
    def body(self, body):
        r"""Sets the body of this BatchDeleteInferDeploymentPodRequest.

        :param body: The body of this BatchDeleteInferDeploymentPodRequest.
        :type body: :class:`huaweicloudsdkmodelarts.v1.BatchDeletePodRequestBody`
        """
        self._body = body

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
        if not isinstance(other, BatchDeleteInferDeploymentPodRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
